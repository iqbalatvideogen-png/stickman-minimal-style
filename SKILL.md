---
name: stickman-minimal-style
description: "Produces calm, minimal stick-figure explainers on a near-white canvas: slender line-art figures with big readable expressions, hand-lettered key words, sticky notes and simple props that build one element at a time on the spoken word, a single grey caption line, and almost no camera movement. Ships a runnable deterministic Canvas2D scene (procedural 2-bone IK stick figures, original stroke lettering, word-anchored builds) in 16:9 and 9:16, a word-to-cue anchoring script, a shot recipe library and variations (dark ink, notebook paper, colour accent, chalkboard). Use when the user asks for a \"stickman explainer\", \"minimal stick figure video\", \"simple line-art explainer\", \"self-help animation with stick figures\", \"productivity explainer with doodles\", \"clean whiteboard-free stick figure video\", or a calm faceless explainer channel in a hand-drawn minimal look."
---

# Stickman minimal explainer

Turns a narrated idea into a quiet, legible stick-figure explainer: one near-white canvas, one or two figures with strong expressions, and diagram elements that appear exactly when the voice names them. The look does the opposite of hype: few colours, no camera tricks, generous empty space, so the idea itself carries the video.

## When to use

- Self-improvement, productivity, psychology, money basics, "how X works" topics that reduce to a few concrete actions or a simple decision.
- Faceless channels that need a repeatable, cheap-to-produce look with clear diagrams.
- 3–12 minute long-form or 30–60 s Shorts where the voice carries the content and the picture clarifies it.

## When not to use

- A visible pen drawing every line is the point: use `whiteboard-sketch-style`.
- A recurring presenter character who talks to camera: use `stickman-talking-host-style`.
- Fast relatable comedy for Shorts: use `stickman-meme-shorts-style`.
- Tense, eerie storytelling: use `stickman-survival-thriller-style`.
- Data-heavy stories with real charts: use `visual-capitalist-data-style`.
- Flat colourful science illustration: use `kurzgesagt-style`.

## Inputs

Ask once, in one batch; default what the user does not answer.

| Input | Default |
|---|---|
| Topic and the one takeaway sentence | required |
| Format | 16:9 long-form; also render 9:16 cut-downs |
| Length | 6–8 min long-form, 45 s Short |
| Voice | creator's own voice, else ElevenLabs via `voiceover-direction` ("Fast explainer" preset) |
| Accent colour use | yellow highlight + red for one warning per section |
| Variation | Default paper (see Variations) |

## Workflow

1. **Brief and gates.** Create the project contract folder (`brief.md`, `research/ledger.md`, `script/script.md`, `voice/`, `storyboard/shots.json`, `scenes/`, `audio/`, `review/`, `out/`). Get approval of topic, then research direction (`deep-topic-research`, `source-verification`). Record each approval in `brief.md` `## Decisions`.
2. **Outline in actions.** Every section must end in something a viewer can do or picture. Write the outline as `[B01]`… beats, each with one visual metaphor (notes pile, decision diamond, calendar, scale, ladder, battery). Approval gate: outline.
3. **Script.** `retention-scriptwriting` with short sentences (8–16 words). Mark the *anchor word* in each beat in `**bold**`: the word the picture reacts to. Approval gate: script.
4. **Voice sample.** 20–30 s via `voiceover-direction` (preset "Fast explainer", slowed to 140–150 WPM for this style; tags `[curious]`, `[matter-of-fact]`, `[warmly]`, one `[wry]` per section at most). Never speed up the voice to fit pictures; fix the pictures. Align to `voice/words.json`. Approval gate: voice.
5. **Cue anchoring.** List every build in `storyboard/cues.json` (`id`, `beat`, `anchor`, `lead`). Run `python3 scripts/anchor_cues.py voice/words.json storyboard/cues.json --out scenes/cues.json`. Exit 1 means a missing anchor word: fix the cue, not the voice.
6. **Style sample.** Copy `templates/scene.html` to `scenes/sample.html`, swap the palette/variation, render 10–20 s in both aspects. Approval gate: style + animated sample.
7. **First full scene**, then **full production**: one `scenes/sNN.html` per 20–60 s section, each reading its cue table. Render: `python3 render_scene.py scenes/s01.html --aspect 16:9 --fps 30 --out out/s01-16x9.mp4`.
8. **Sound and mix** with `sound-design-mix` from each scene's `__scene.events`. Assemble with `video-assembly-render`. Review with `video-quality-review`.

## Style bible

**Canvas and palette (Default paper)**

| Role | Hex | Use |
|---|---|---|
| Paper | `#FDFDFC` | whole frame; never pure white |
| Grid | `rgba(76,90,105,.045)`, 60 px | optional, above caption band only |
| Ink | `#1C1C1E` | figures, lettering, outlines |
| Caption | `#535353` | single caption line |
| Highlight | `#F4C542` | marker swipe behind one key word |
| Warning | `#E0483C` | one underline / cross per section |
| Good | `#3E9A5C` | ticks, "yes" path |
| Navy | `#24395E` | secondary diagram ink |
| Note fills | `#F9DE76`, `#FBC9B8` | sticky notes and cards |

**Figures.** Monoline ink, line width ≈ 0.07 × the rig unit (torso length = 1 unit), round caps. Head radius 0.30–0.36 units; legs 1.2 units; slender limbs, figure about 4.5 heads tall. Faces carry the emotion: dot eyes, one brow line, and a mouth from the set flat / smile / frown / "o" / wavy. Expressions change on the anchor word, with a 0.15 s squash of the head. Planted feet never slide; when a figure must move, use the gait from `walk-cycle-character-motion`. Arms use 2-bone IK to reach props (hands land on the object, elbows bend away from the body).

**Lettering.** Original monoline caps (stroke font in the template), drawn on in pen order over 0.35–0.7 s, slight seeded wobble (≤1.5 % of cap height) and per-letter tilt (≤1°). Title words 70–110 px (1080p); labels 34–48 px. Maximum 4 words per on-screen label.

**Builds.** One new element per anchor word. Each element enters by spring pop (overshoot 6–10 %, settle 0.35 s) or by stroke draw-on (0.3–0.8 s). Diagram arrows draw from tail to head in 0.4 s. Things leave by shrinking to 0 in 0.25 s with `E.in`; never fade the whole frame to change topic, swap the stage on a clean cut instead.

**Timing.** Element starts 0.08–0.15 s before its anchor word onset. Hold every finished diagram ≥ 1.2 s after the last build before clearing. Section change: hard cut on a breath (gap ≥ 0.35 s in `words.json`).

**Camera.** Locked. Allowed: one slow push of 3–5 % over a whole beat to mark the key idea, never more than once per minute.

**Captions.** Single line, sentence case or caps as chosen, `#535353`, 34–40 px (16:9) / 44–52 px (9:16), centred at y≈1000 (16:9) or y≈1640 (9:16); ≤ 42 characters; changes at phrase boundaries, never mid-phrase. In 9:16 a `|` in the caption source marks the line break.

**SFX palette** (from `sound-design-mix`, −24 to −16 dB under voice): soft pop for each note, marker squeak for underline, pencil tick for check marks, paper slide for moves, one low "thunk" for a warning. Music: light acoustic or felt piano bed ducked ≈ −9 dB under voice; no music during the key sentence of each section.

**Safe areas.** 16:9 x 96–1824, y 72–988 (caption band below 960 kept clear of diagrams). 9:16 x 72–1008, y 140–1700.

## Variations

1. **Default paper**: table above.
2. **Dark ink**: paper `#17181B`, ink `#ECEAE4`, caption `#9A9A9A`, highlight `#E9B949`, warning `#FF6B5B`. Grid off. Good for night/sleep/mind topics.
3. **Notebook paper**: paper `#FBF8EF`, blue rules `rgba(70,110,190,.18)` every 48 px, red margin line `#E06A6A` at x=150, ink `#22303F`, highlight `#FFE27A`. Lettering wobble 2 %.
4. **Colour accent**: Default paper plus one brand accent (for example `#2F7BEF`) used only for the hero figure's scarf or tie and the single most important word per section.
5. **Chalkboard**: board `#24302A` with seeded speckle grain α 0.05, chalk `#EDEDE3`, yellow chalk `#F2D46B`, lines widened 15 % with 0.85 alpha and a dry-brush edge (`jitterPts` amplitude 0.8 px).

Switch by editing `PAL` at the top of the scene script; all drawing reads from it.

## The template

`templates/scene.html` is a 16 s runnable sample ("The two-minute rule"): sticky-note overload, a decision diamond with YES/NO branches, a calendar that absorbs the big tasks, and a highlighted payoff phrase. It implements the Scene HTML contract (`?aspect=16:9|9:16`, `?capture=1`, `window.__scene` with `renderAt`, `events`, `texts`). Read `references/stick-rig.md` before editing it. Key functions: `drawFigure` (IK rig and faces), `letters` (stroke lettering with progress), `spring`/`seg` (timing), `POSE` (pose library).

## Demo

`examples/demo/` holds a 41.6 s silent film with burned-in CC, "Why you can't tickle yourself": six beats on the paper canvas (split hook with SAME TOUCH?, the brain's forecast copy, compare-and-mute with MATCH, a second person walking in with planted feet for SURPRISE, the FELT / MUTED split with the one slow push, a shrug gag). Every label is built on a caption word; no diagram ever sits in the caption band. Rebuild: `python3 tools/make_demo.py stickman-minimal-style`.

## Quality checklist

- [ ] Every visual build lands within 0.15 s of its anchor word (spot-check 5 at random against `words.json`).
- [ ] Never more than one element building at the same moment unless they are one group.
- [ ] No feet slide; IK hands touch the props they hold (zoom to 200 % on 3 frames).
- [ ] One caption line, ≤ 42 characters, inside the safe area, never covering a diagram.
- [ ] At most one underline and one highlight per section.
- [ ] Both aspects rendered and checked at 4+ timestamps; no console errors.
- [ ] Voice at natural speed; loudness −14 LUFS, −1.5 dBTP.
- [ ] Facts in labels match `research/ledger.md`; nothing on screen that the ledger does not support.

## Common mistakes

- Drawing everything at once at the start of a beat. Build on the anchor words instead.
- Text paragraphs on screen. Labels are ≤ 4 words; the voice says the rest.
- Neutral faces. In this style the face is the emotional channel; change it at least once per beat.
- Camera moves to "add energy". They break the calm; add a build or a cut instead.
- Pure white `#FFFFFF` background and pure black ink: harsh on screens; use the paper and ink values.
- Walk phase from time (`gait(t * k)`): feet skate. Use `gait(walkPhase(distancePx, s, stride))` so the planted foot moves exactly as far back as the body moves forward (`references/stick-rig.md`).
- A tick or underline placed at a fixed offset from a centred word: it collides with the last letter. Anchor it at `x + textWidth(word, cap) / 2 + gap`.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Builds feel late | Increase `lead` to 0.15 s; check the aligner did not shift words (re-align). |
| Lettering looks mechanical | Raise wobble seed variety; vary per-letter tilt; keep the draw-on slower than 0.04 s per letter. |
| Figure looks stiff | Add `breath` (±1 % torso scale at 0.25 Hz) and a head tilt of 3–5° on reactions. |
| 9:16 feels empty | Scale notes and figures 1.2–1.35×, stack diagram vertically, move caption to y≈1640. |
| Stray dots at stroke starts | Zero-length partial strokes; the template's `ink()` already skips paths under 0.5 px. Keep that guard. |
| Anchor script exits 1 | The anchor phrase differs from the spoken words (numbers, contractions). Use the words as aligned. |

## Works with

- `video-explainer` (pipeline and gates), `retention-scriptwriting`, `voiceover-direction`, `storyboard-shot-planning`.
- `walk-cycle-character-motion` for any walking or running figure; `character-design-consistency` for a recurring hero.
- `deterministic-canvas-engine` for the engine rules this template follows; `video-assembly-render`, `sound-design-mix`, `video-quality-review`.
- Siblings in the same family: `whiteboard-sketch-style`, `stickman-talking-host-style`, `stickman-meme-shorts-style`, `stickman-survival-thriller-style`, `stickman-desktop-action-style`.

References: `references/stick-rig.md` (contract, code map, rig units, IK recipes, adding a beat), `references/shot-recipes.md` (12 reusable diagram beats). Example: `examples/procrastination-short.md`.
