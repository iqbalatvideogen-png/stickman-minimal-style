# Stickman Minimal Explainer

> Deadpan minimal line-art stick figures, hand-lettered key words and stepped diagrams.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Stickman and character styles). Version 1.3.1.

Produces calm, minimal stick-figure explainers on a near-white canvas: slender line-art figures with big readable expressions, hand-lettered key words, sticky notes and simple props that build one element at a time on the spoken word, a single grey caption line, and almost no camera movement. Ships a runnable deterministic Canvas2D scene (procedural 2-bone IK stick figures, original stroke lettering, word-anchored builds) in 16:9 and 9:16, a word-to-cue anchoring script, a shot recipe library and variations (dark ink, notebook paper, colour accent, chalkboard). Use when the user asks for a "stickman explainer", "minimal stick figure video", "simple line-art explainer", "self-help animation with stick figures", "productivity explainer with doodles", "clean whiteboard-free stick figure video", or a calm faceless explainer channel in a hand-drawn minimal look.

## Demo film

[![Why you can't tickle yourself](examples/demo/preview.gif)](examples/demo/demo-16x9.mp4)

**Why you can't tickle yourself**: Same fingers, same spot: a minimal stick-figure explainer on how the brain predicts and mutes the touch it causes itself, and why someone else's tickle gets through.
42 s · 16:9 · no narration, the script is shown as captions (CC) · [watch the full film](examples/demo/demo-16x9.mp4) · [captions file](examples/demo/cc.srt) · [poster](examples/demo/poster.jpg)

The film is rendered entirely from code by this skill ([`demo.html`](examples/demo/demo.html)). Rebuild it from the
central repository with `python3 tools/make_demo.py stickman-minimal-style`.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/stickman-minimal-style.git ~/.claude/skills/stickman-minimal-style
```

Project-only install: clone into `<your-project>/.claude/skills/stickman-minimal-style` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `stickman-minimal-style` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the stickman-minimal-style skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  procrastination-short.md
  demo/
    cc.srt
    demo-16x9.mp4
    demo.html
    demo.json
    poster.jpg
    preview.gif
    readcheck.json
references/
  shot-recipes.md
  stick-rig.md
scripts/
  anchor_cues.py
templates/
  scene.html
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Inspired by the publicly visible techniques of Casually Explained, CGP Grey. This is an independent, original skill: it is not affiliated with or endorsed by them, and it contains none of their assets. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
