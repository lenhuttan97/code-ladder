---
name: video-storyboard
description: Use when a code-ladder video script is approved and scenes, assets, layout, camera moves, transitions or sound must be chosen, when writing or fixing `STORYBOARD.md`, or when deciding between a 2D scene, a ManimCE formula clip or a Three.js 3D scene.
---

# video-storyboard — approved script → approved storyboard (Steps 5–11)

Process owner: `docs/specs/2026-12-19-video-skills.md` ("Quy trình"). This is
the SDD **Plan** phase: the storyboard is the plan, the 22-step table in
`PLAN-<fmt>.md` is the task list. It ends at the ⛔ Q checkpoint of Step 11.

Before Step 5: `PLAN-<fmt>.md` must show Step 4 `done` (Q approved the script).
Otherwise go back to `video-script`. Update the plan row after every step.

Commands run from `video-engine/tools/` unless stated.

## Steps

| Step | Do | Done when (go on) | Not met |
|---|---|---|---|
| 5 | Scaffold (worker): `uv run python -m video_tools.scaffold <group>/<track> <nnn>-<slug> <fmt>` (group/track from the lesson path `tracks/<group>/<track>/`) | `STORYBOARD-<fmt>.md` and `<fmt>/` exist in the production folder | quote the error |
| 6 | One scene per script line, chosen from `video-engine/schema/scene-catalog.json`; copy the line into `voiceover:`; fill every required slot (`slots:` JSON). Use the "Choosing 2D, formula or 3D" table. | every scene has a catalog `type`, its required slots and its voice line | choose again |
| 7 | Asset list (section "Build list"): every SFX/icon/illustration/clip is a library id from `video-engine/library/index.json`, or `NEW:` + what + source URL + licence. Build/fetch the `NEW:` items, add them to the library, replace with ids. A clip made in this repo (Manim, 3D) is not a library item: list it as `DONE: <clip> — made by <script path>`. Library ids of background music exist but are never used. | `uv run python -m video_tools.library check` prints OK; no `NEW:` left without a source | other source, or draw it |
| 8 | Layout per scene (`- layout:` line). 9:16: aim for the platform safe area — text and key art in y 288–1248, x 120–888, and only to x 780 below y 840. It is a guideline: break it when the layout needs it and write why. 16:9: the scene's `.is-wide` layout (each scene reads its own `data-width`/`data-height`). | every scene has a `layout:` line; every break has a reason | change the layout |
| 9 | Camera, transitions, sound per scene (`- camera:`, `- transition_in:`, `- sound:`). Rules below. | every scene has the three lines; "Sound cue sheet" filled with word anchors | complete them |
| 10 | Worker: `uv run python -m video_tools.check_storyboard <production>/STORYBOARD-<fmt>.md` | 0 errors (`[LỖI]`). The tool does not check `layout`/`camera`/`transition_in`/`sound`: the lead reads those lines against the rules below before Step 11 | back to the step the error names (6–9) |
| 11 ⛔ | Send Q the storyboard table + build list. | Q approves (log in "Q decisions") | back to the step Q names |

## Choosing 2D, formula or 3D

| Need | Scene | How |
|---|---|---|
| Anything 2D: text, cards, code, terminal, flow, compare, numbers | HyperFrames scenes in `video-engine/scenes/hyperframes/` | default; see `gallery/` for each scene |
| A formula that builds up symbol by symbol | `formula` (ManimCE) | write `Text` objects (no LaTeX installed) in `video-engine/clips/manim/<name>.py` like `formula_hash_index.py`, one `Scene` class named after the idea (`BigONSquared`); render `uv run manim -qh --transparent --format webm <name>.py <Scene>` (run in `clips/manim/`); WebM VP9 keeps alpha (a `.mov` does not play with alpha in Chromium); the clip goes to `<fmt>/assets/`; slot `formula.clip` = `assets/<name>.webm` (relative to the project) |
| Space, layers or movement 2D cannot show (layers of a system, a name moving to another value, indexed cells) | `scene-3d` (Three.js, in-page, seek-safe) | slots, limits and an example in `video-engine/scenes/scene-3d/spec.md`: model `stack` or `boxes`, items light up on their word (`at`); works in 16:9 and 9:16 (`boxes`: at most 5 cells in 9:16); at most four in a long video, one in a short one. Which idea fits which model: `docs/video-style.md`, "Khi nào dùng 3D" |
| Another 3D or effect | HyperFrames registry | `node <repo>/.claude/skills/hyperframes/scripts/plugin-cli.mjs catalog --query "<idea>" --json`, then restyle to the kit |

## Scenes with several items: `board`

Use `board` (`video-engine/scenes/board/spec.md`) for cards, rows, a chat, bars,
steps or two columns: each item lights up on its own word (`at`). The older
scenes run on fixed beats of about 8 s, so they do not follow a long line. A
person on screen is always the mascot, named Code Ladder.

## Camera, transitions, sound rules

- **Camera**: every content scene drifts (`scale 1 → 1.035` over the clip; built
  into the scenes). Add a **punch-in** (`camera: punch-in <target> at "<word>"`)
  when the voice points at one code line or one node: tween `scale`/`x`/`y` on a
  wrapper inside the clip, ease `power2.inOut`
  (`.claude/skills/hyperframes/references/motion.md`). No still frame > 3 s.
- **Transitions**: the first scene (hook) is `transition_in: cut`; the intro
  scene that follows it is `transition_in: intro` (it overlaps the hook); every
  other scene is `transition_in: xfade` (0.4 s crossfade + whoosh).
  `video_tools.xfade` builds them in Step 16; do not hand-write them.
- **Sound**: no background music. Voice + SFX only. Whoosh at every cut (added
  by `xfade`); intro has its own typing/click/sting; at most one other SFX per
  4–5 s, anchored to a word (`sound: <library id> @ "<word>"`). After a question
  write `- hold: 1s clock`: a pause of about 2 s with a soft clock (never longer).
  The next scene is the answer and shows every item asked (`docs/video-style.md`,
  "Câu hỏi, khoảng dừng và đáp án").
- **Captions**: short video burns captions in; long video has none in the
  picture (an `.srt` is exported in Step 21).

## Open visual choices (antialgorithm)

For a choice `docs/video-style.md` leaves open (a new illustration, diagram look,
thumbnail, an analogy picture), use the `antialgorithm` skill
(`.claude/skills/antialgorithm/SKILL.md`; workers read it by path). The video
style wins: palette, mascot, fonts, safe area and scene catalog are fixed and
`antialgorithm` must not change them. Its scripts need `numpy` and `Pillow`
(not installed; ask Q first) and only work on SVG, not on HyperFrames HTML.
Record the one-sentence reason for each such choice in the plan Notes.

## Common mistakes

| Mistake | Fix |
|---|---|
| `scene-3d` for a plain list or comparison | `board`; 3D only when depth or movement explains it |
| Formula clip rendered as `.mov` | `--format webm` (alpha) |
| Background music in the cue sheet | remove it |
| Hard cut (`transition_in: cut`) after the hook | `xfade` |
| Storyboard sent to build before Q approved | Step 11 is a stop |

Next: `video-build`.
