# Worked example: a 45 s Short on "the two-minute rule"

Hypothetical project used to show the method end to end. The idea is a common productivity heuristic; the script makes no statistical claims, so the research ledger only records where the heuristic is commonly attributed and that it is advice, not a finding.

## brief.md (excerpt)

```
Topic: the two-minute rule for small tasks
Takeaway: if it takes under two minutes, do it now; everything bigger goes on the calendar
Format: 9:16 Short, 45 s, plus a 16:9 version
Style: stickman-minimal-style, Default paper
Voice: own voice (fallback ElevenLabs, preset Fast explainer at 150 WPM)
## Decisions
- 2026-12-02 topic approved
- 2026-12-02 outline approved (4 beats)
- 2026-12-03 script approved
- 2026-12-03 voice sample approved (take 2, warmer)
- 2026-12-04 style sample approved (templates/scene.html, 9:16)
```

## script/script.md

```
[B01] Your list has forty things on it. **Forty.** And every one feels urgent.
[B02] Try one **rule**. Ask: does this take less than **two minutes**?
[B03] **Yes**? Do it now. Reply, file, rinse the cup. **Done**.
[B04] **No**? It does not go back on the list. It goes on the **calendar**, with a time.
[B05] Small things vanish. Big things get a slot. Your head gets **quieter**.
```

## voice/narration.tagged.txt (ElevenLabs path)

```
[matter-of-fact] Your list has forty things on it. [short pause] Forty. [wry] And every one feels urgent.
[curious] Try one rule. Ask: does this take less than two minutes?
[confidently] Yes? Do it now. Reply, file, rinse the cup. Done.
No? It does not go back on the list. [short pause] It goes on the calendar, with a time.
[warmly] Small things vanish. Big things get a slot. Your head gets quieter.
```

## storyboard/cues.json (excerpt)

```json
[
 {"id": "notes",    "beat": "B01", "anchor": "forty",     "lead": 0.10, "occurrence": 1},
 {"id": "underline","beat": "B01", "anchor": "forty",     "lead": 0.05, "occurrence": 2},
 {"id": "title",    "beat": "B02", "anchor": "rule",      "lead": 0.12},
 {"id": "diamond",  "beat": "B02", "anchor": "two minutes"},
 {"id": "yes",      "beat": "B03", "anchor": "yes"},
 {"id": "tick",     "beat": "B03", "anchor": "done",      "lead": 0.0},
 {"id": "no",       "beat": "B04", "anchor": "no"},
 {"id": "calendar", "beat": "B04", "anchor": "calendar"},
 {"id": "payoff",   "beat": "B05", "anchor": "quieter",   "lead": 0.2}
]
```

`python3 scripts/anchor_cues.py voice/words.json storyboard/cues.json --out scenes/cues.json` turns these into absolute times; paste them into the timing table at the top of the scene script.

## storyboard/shots.json (excerpt)

```json
[
 {"id": "S1", "beat": "B01", "start": 0.0, "end": 7.8, "visual": "notes overload, worried figure",
  "camera": "locked", "text_on_screen": "TOO MUCH?", "sfx": "pops x9, thunk", "style_skill": "stickman-minimal-style"},
 {"id": "S2", "beat": "B02-B04", "start": 7.8, "end": 31.0, "visual": "diamond, YES/NO branches, calendar",
  "camera": "locked; 4% push during B04", "text_on_screen": "THE 2-MINUTE RULE / DO IT NOW / PLAN IT", "sfx": "ticks, paper slides", "style_skill": "stickman-minimal-style"},
 {"id": "S3", "beat": "B05", "start": 31.0, "end": 45.0, "visual": "notes vanish, calendar holds, payoff highlight",
  "camera": "locked", "text_on_screen": "LESS NOISE.", "sfx": "soft clicks, warm chime", "style_skill": "stickman-minimal-style"}
]
```

## Review notes from the sample pass

- 9:16 first render: notes too small and the stage felt empty below the diamond. Fix applied: note scale 1.3, YES/NO outcomes moved to y≈1100, figure to y≈1510 (now the template default).
- The check mark overlapped "DO IT NOW": it is now placed right of the label using `textWidth`.
- Pacing check: 9 builds in 45 s (one per 5 s) is the floor for a Short; the 16 s template compresses the same beats for preview.
