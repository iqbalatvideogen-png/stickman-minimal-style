#!/usr/bin/env python3
"""Anchor visual builds to spoken words.

Inputs
  words.json  : [{"w": "two", "s": 5.42, "e": 5.61}, ...]   (voice/words.json from the aligner)
  cues.json   : [{"id": "title", "beat": "B02", "anchor": "two-minute rule", "lead": 0.12, "occurrence": 1}, ...]
                anchor = one or more consecutive words (case and punctuation ignored)
                lead   = seconds the build starts BEFORE the word onset (default --lead)
                occurrence = which match to use when the phrase repeats (1-based)

Output (stdout or --out): [{"id", "beat", "anchor", "t", "word_s", "word_e"}] sorted by t,
ready to paste into the scene as a CUES table. Unmatched anchors are an error.

Exit codes: 0 all anchored, 1 some anchors not found, 2 unreadable input.

Example
  python3 anchor_cues.py voice/words.json storyboard/cues.json --lead 0.1 --out scenes/cues.json
  python3 anchor_cues.py --demo     # self-test with built-in data
"""
import argparse
import json
import re
import sys


def norm(w):
    return re.sub(r"[^a-z0-9]+", "", w.lower())


def anchor(words, cues, lead):
    toks = [norm(w["w"]) for w in words]
    out, missing = [], []
    for c in cues:
        phrase = [norm(p) for p in re.split(r"[\s-]+", c["anchor"]) if norm(p)]
        want, seen, hit = int(c.get("occurrence", 1)), 0, None
        for i in range(len(toks) - len(phrase) + 1):
            if toks[i:i + len(phrase)] == phrase:
                seen += 1
                if seen == want:
                    hit = i
                    break
        if hit is None:
            missing.append(c.get("id", c["anchor"]))
            continue
        s, e = words[hit]["s"], words[hit + len(phrase) - 1]["e"]
        out.append({"id": c.get("id"), "beat": c.get("beat"), "anchor": c["anchor"],
                    "t": round(max(0.0, s - float(c.get("lead", lead))), 3), "word_s": s, "word_e": e})
    out.sort(key=lambda r: r["t"])
    return out, missing


def main():
    ap = argparse.ArgumentParser(description="Map cue anchor words to times from words.json.")
    ap.add_argument("words", nargs="?", help="words.json")
    ap.add_argument("cues", nargs="?", help="cues.json")
    ap.add_argument("--lead", type=float, default=0.1, help="default seconds before word onset (default 0.1)")
    ap.add_argument("--out", help="write JSON here instead of stdout")
    ap.add_argument("--demo", action="store_true", help="run on built-in sample data")
    a = ap.parse_args()
    if a.demo:
        text = "if a task takes less than two minutes do it now everything else goes on the calendar"
        words, t = [], 0.4
        for w in text.split():
            d = 0.12 + 0.03 * len(w)
            words.append({"w": w, "s": round(t, 3), "e": round(t + d, 3)})
            t += d + 0.06
        cues = [{"id": "title", "anchor": "two minutes"}, {"id": "yes", "anchor": "do it now", "lead": 0.2},
                {"id": "calendar", "anchor": "calendar"}]
    else:
        if not (a.words and a.cues):
            ap.error("give words.json and cues.json, or --demo")
        try:
            words, cues = json.load(open(a.words)), json.load(open(a.cues))
        except (OSError, ValueError) as e:
            print(f"cannot read input: {e}", file=sys.stderr)
            sys.exit(2)
    out, missing = anchor(words, cues, a.lead)
    txt = json.dumps(out, indent=1)
    if a.out:
        open(a.out, "w").write(txt)
    else:
        print(txt)
    for m in missing:
        print(f"ERROR: anchor not found for cue {m}", file=sys.stderr)
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
