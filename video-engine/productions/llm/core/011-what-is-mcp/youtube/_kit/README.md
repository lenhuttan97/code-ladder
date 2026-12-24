# HyperFrames kit

Shared tokens, safe zone, captions and transition helpers for HyperFrames projects
in `video-engine/`. Each production copies these files into its own project so the
project stays self-contained and renders without network access.

## Files

| File | Job |
|---|---|
| `kit.css` | `@font-face` for EB Garamond, Inter and JetBrains Mono from `assets/fonts/`; color tokens from `docs/video-style.md`; `.safe` box for 1080×1920; `.caption-band` and caption styles; `.kicker` + `.kicker-star`. |
| `transitions.js` | `fadeThrough(tl, outSel, inSel, at)`, `slideIn(tl, sel, at, dir)`, `whipPanCut(tl, outSel, inSel, at)`. Every tween is `gsap.fromTo`. |
| `syntax.js` | Regex tokenizer for Java, Python and JavaScript. `HFSyntax.highlight(source, lang)` returns escaped `<span class="tok-…">` markup; `detectLanguage(source)` guesses the language for scenes without a language slot. |
| `captions.html` | Captions sub-composition with composition id `captions`. Reads word timings from a `captions` JSON variable, paginates 3–5 words per group, and colors the active word yellow `--c-6` (`#FFD23F`). |

## Copy into a production project

Run from the repository root, with `<project>` as the HyperFrames project folder:

```bash
cp video-engine/scenes/hyperframes/_kit/kit.css <project>/kit.css
cp video-engine/scenes/hyperframes/_kit/transitions.js <project>/transitions.js
cp video-engine/scenes/hyperframes/_kit/syntax.js <project>/syntax.js
mkdir -p <project>/compositions <project>/assets/fonts
cp video-engine/scenes/hyperframes/_kit/captions.html <project>/compositions/captions.html
cp video-engine/brand/fonts/EBGaramond-VF.ttf \
   video-engine/brand/fonts/EBGaramond-Italic-VF.ttf \
   video-engine/brand/fonts/Inter-VF.ttf \
   video-engine/brand/fonts/JetBrainsMono-VF.ttf \
   <project>/assets/fonts/
```

In `index.html`:

```html
<link rel="stylesheet" href="kit.css" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<script src="transitions.js"></script>
<script src="syntax.js"></script>
```

`kit.css` resolves its `@font-face` URLs as `assets/fonts/…` relative to the project
root, so keep `kit.css` at the project root. Copy only fonts from
`video-engine/brand/fonts/`; do not use the bundled preset fonts.

## 16:9 layout (1920×1080)

- Put `data-resolution="landscape"` on `<html>` of the project; `kit.css` then moves the
  content zone to x 160–1760, y 110–870 and the caption band to y 905–1015.
- In the project's copy of each scene, set the scene root to `data-width="1920"
  data-height="1080"`. Each scene script reads that value from its own
  `[data-composition-id]` and adds `.is-wide` to its clip; the scene's `.is-wide` rules
  switch the column to a two-column grid (kicker on top). Scene CSS is scoped, so
  `html[...]` selectors inside a scene do not apply; CSS variables from `kit.css` do.
- Done for hook, title, analogy, diagram (a plain chain runs left to right; a fan keeps the
  vertical layout), code (9 lines a page, output on the right) and terminal (terminal only;
  the code scene before it shows the source). Intro is centered and fits both. Other scenes
  still use the 9:16 layout. Sample: `video-engine/productions/java/core/019-hashmap/youtube/`.

## 9:16 layout (1080×1920)

Q's channel layout (2026-12-18) replaces the old strict safe box:

- Content zone: `y 240–1380` in a centered column `x 120–960` (center `x 540`); readable
  text must stay `x <= 888`; visuals may reach `960`.
- `.content-column` is that box: `left: 120px; top: 240px; width: 840px; height: 1140px`.
- `.caption-band` sits at `x 120–960`, `y 1400–1520`, centered.
- `y 0–240` and `y 1540–1920` are background only.
- Palette "night": night `#0F1B2D`; card `#17283F` / card-strong `#1E3350`; code
  `#0A1422`; text `#E8EEF7`; muted `#93A6C2`; warn `#FFC857`. Semantic colors (2026-12-19):
  `--c-1`…`--c-6` (blue, mint, violet, pink, orange, yellow) cycle over items of one kind;
  `--ok` `#3DDC84` and `--err` `#FF5C6C` mean right and wrong. `--brand` comes from
  `data-track` on `<html>` (java, python, nodejs, database, queue, react, react-native,
  llm; default cyan) and `--accent` follows it. A group may override the whole palette
  (python does), and a theme may use `data-level` (L0–L4) to shift its background (python does not). Scenes paint `--scene-bg`: night plus a
  brand glow. Scripts read these with `getComputedStyle(document.documentElement)`.
  No side rails or decorative bands; beats come from content. Nothing readable under
  28 px.

## Kicker with SVG star

JetBrains Mono has no `✱` glyph, so draw it with inline SVG and keep the text in
`.kicker`:

```html
<div class="kicker">
  <svg class="kicker-star" viewBox="0 0 24 24" aria-hidden="true">
    <path
      d="M12 1v22M1 12h22M4.2 4.2l15.6 15.6M19.8 4.2L4.2 19.8"
      fill="none"
      stroke="currentColor"
      stroke-width="2.6"
      stroke-linecap="round"
    />
  </svg>
  <span>JAVA #000</span>
</div>
```

Kicker text is 2–5 uppercase words in JetBrains Mono, starting with the accent star.

## Captions sub-composition

Mount one captions host on its own track with `data-track-kind="captions"`. The
host id, the sub-composition's `data-composition-id`, and its timeline key must all
be `captions`. The `captions` variable is a JSON string of word objects:

```html
<div
  id="captions"
  data-composition-id="captions"
  data-composition-src="compositions/captions.html"
  data-start="0"
  data-duration="3"
  data-track-index="2"
  data-track-kind="captions"
  data-width="1080"
  data-height="1920"
  data-variable-values='{"captions":"[{\"id\":\"w0\",\"text\":\"Ừ,\",\"start\":0.2,\"end\":0.8},{\"id\":\"w1\",\"text\":\"ăn\",\"start\":0.8,\"end\":1.5},{\"id\":\"w2\",\"text\":\"đơn giản.\",\"start\":1.5,\"end\":2.4}]"}'
></div>
```

Each word has `id`, `text`, `start` and `end` in seconds. Pages hold 3–5 words and
break early after sentence punctuation or a pause of at least 150 ms. The group
opens at its first word's start (at least 0.1 s), the current word gets class
`is-active` (color `--c-6`, `#FFD23F`), spoken words get `is-spoken`, and the group fades
out and hides at its last word's end.

## Transitions

Load `transitions.js` before scene scripts and call the helpers from the scene's
paused GSAP timeline. Targets must be inner elements, not `.clip` elements.

```js
slideIn(tl, "#demo-kicker", 0, "left");
fadeThrough(tl, "#old-panel", "#new-panel", 2.4);
whipPanCut(tl, "#panel-a", "#panel-b", 4.0);
```

`slideIn`'s `dir` is the edge entered from: `left`, `right`, `top`/`up`, or
`bottom`/`down`. Transitions use CSS/GSAP only; no WebGL is involved.

## Syntax colors in code

Load `syntax.js` at the project root beside `kit.css`. Code blocks call
`HFSyntax.highlight(line, lang)` and let the shared `.tok-*` classes in `kit.css`
apply VS Code Dark Modern colors (`--syn-*` variables from `docs/video-style.md`).
`highlight` escapes HTML markup before tokenizing; do not pass its output through
another HTML escape.

```js
var html = window.HFSyntax.highlight('System.out.println("Hello");', "java");
src.innerHTML = html;
```

Supported languages: `java`, `python`, `javascript` (aliases `js`, `node`,
`py`). For scenes without a language slot, `HFSyntax.detectLanguage(source)`
returns `java`, `python` or `javascript`. A spoken code line keeps its syntax
colors; mark it with a `--card-strong` background band and a 6 px `--accent`
bar on the left.

Run the tokenizer self-check from the repository root or from this folder:

```bash
node video-engine/scenes/hyperframes/_kit/syntax.test.mjs
```

## Demo

`../gallery/` is a working 1080×1920 project that copies these files and uses
them in every scene template (intro long and short, title, hook, diagram, analogy,
summary, cta, code, mistake, compare, stat, terminal, react). Render:
`npx hyperframes render -o ../../../out/demo/gallery.mp4`.
Check it with:

```bash
cd video-engine/scenes/hyperframes/gallery
npx hyperframes check --json
npx hyperframes snapshot --at 1
```
