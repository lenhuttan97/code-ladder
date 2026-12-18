# Video Production Framework Implementation Plan (phase 1: HyperFrames, 9:16)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn `video-engine/` into a self-contained video package with an engine-neutral core (scene catalog, storyboard format, cumulative asset library, checks), a HyperFrames kit and 9:16 scene templates, then prove it end to end on one new L1 lesson rendered as a TikTok video.

**Architecture:** Lesson documents stay in `tracks/`; everything video lives in `video-engine/`. The core is data, not engine code: `schema/scene-catalog.json` names every scene type, its slots and duration ranges; a production's `STORYBOARD.md` (HyperFrames storyboard format, our keys under `extra`) fills those slots with library ids. HyperFrames is the compositor: each scene type is one sub-composition whose slots are HyperFrames composition variables, mounted with `data-variable-values`. Other engines (ManimCE now, Remotion/Three.js/VHS later) only produce clips the compositor places.

**Tech Stack:** HyperFrames CLI (`npx hyperframes`, installed) with GSAP; FFmpeg (installed); Python 3.12+ stdlib only for tools (`unittest`, `json`, `re`, `subprocess`), run through `uv` like `voice/`; ManimCE 0.22.1 (installed, `video-engine/manim/`); VieNeu-TTS (installed). No new dependency.

**Spec:** `docs/specs/2026-12-17-video-production-framework-design.md` (plan lives in `docs/plans/`)

## Global Constraints

- `tracks/<track>/L<n>-<level>/<nnn>-<slug>/` holds only `lesson.md`, `quiz.md`, `code/`. No video file there.
- Every video file lives under `video-engine/`. Each top folder there has a `README.md` stating its one job.
- Phase 1 builds 1080×1920 scene templates only; every scene `spec.md` still describes both 16:9 and 9:16 layouts.
- Scene types (ids fixed): `hook`, `title`, `analogy`, `diagram`, `code`, `terminal`, `compare`, `mistake`, `stat`, `formula`, `scene-3d`, `summary`, `cta`. Adding one needs Q.
- Every scene type has `engine` (default `hyperframes`). `formula` = `manim`, `scene-3d` = `three` (spec only in phase 1).
- 9:16 channel layout (Q, 2026-12-18; replaces the generic `vertical.md` zone): content y 240–1380 in a centered column x 120–960, readable text x ≤ 888; captions y 1400–1520 centered; y 0–240 and 1540–1920 background only. `outside_safe_zone` warnings inside this layout are accepted. Nothing readable under 28 px.
- Palette "night" (Q, 2026-12-18): night `#0F1B2D`, card `#17283F`/`#1E3350`, code `#0A1422`, text `#E8EEF7`, muted `#93A6C2`, accent `#4FC3F7` (one per frame), warn `#FFC857` (mistakes only). One solid full-bleed background per scene; no side rails, no decorative bands; beats come from content.
- Main visual ≥ 60% of the safe zone; no blank frame; frame 0 not blank.
- Beat: a visible change every 3–5 s tied to a spoken anchor word; never still > 3 s (TikTok). Scene length TikTok 6–12 s, YouTube 10–25 s.
- Code shown by line or block, never char by char. Captions 3–5 words per page, active word accent `#4FC3F7`, in the caption band.
- Transitions: HTML/CSS/GSAP only, no WebGL shader transitions.
- Fonts only from `video-engine/brand/fonts/` (EB Garamond, Inter, JetBrains Mono). All on-screen text Vietnamese.
- Audio: final −14 LUFS ± 1, true peak ≤ −1.5 dBTP; BGM 18–20 dB under voice; no lyrics; ≤ 1 SFX per 4–5 s; no SFX on two consecutive cuts; whoosh 400–500 ms peaking on the cut.
- Library id: `<type>__<subtype>__<descriptor>__v<n>` (lowercase, `-` inside parts); never overwrite a file, bump `v`; no file without an index entry; license checked on the source page when downloaded (`last_verified`).
- Moves use `git mv`. Commit only when Q asks; stage paths one by one.
- Installing a tool (VHS, LaTeX, `three`, Remotion) needs Q. Downloading library assets does not.

## Review Focus

- Vietnamese diacritics (`ă â đ ê ô ơ ư` + tones) in every scene: a fallback font renders boxes or wrong marks. Task 6 kit demo snapshot must show `Ừ, ăn đơn giản` correctly; every scene demo text includes diacritics.
- Code longer than the 9:16 panel: must split by highlight range, never shrink below 28 px. Task 8 `code` spec defines max lines per page; demo uses a 30-line file.
- Storyboard references an id that is in `index.json` but whose file is missing on disk: checker must fail. Test in Task 4.
- Voice longer or shorter than the storyboard total: assembly must follow voice length (`data-duration` = voice). Task 10 checks storyboard sum vs WAV duration, warns over ±10%.
- Caption band overlapping on-screen labels at the safe-zone bottom: Task 6 kit reserves a caption band; `frame_check` reports overlap via `outside_safe_zone` from `npx hyperframes check`.

## Progress (updated by the lead after each review)

Q chose (2026-12-18): implement on `master`, two OpenCode workers in parallel
(`t1d`: restructure, kit, scenes; `t1g`: core, tools, library), lead reviews
every task against this plan and the spec before the next one starts. No
commit until Q asks.

| Task | Status | Evidence (lead re-ran) |
|---|---|---|
| 1 Clean start | partial | branch `master` chosen; commits deferred to Q |
| 2 Restructure | done | `git status` shows renames; `find tracks -path '*/video*'` empty; `tts.py --help` usage; manim PASSED, latex FAILED (as before); mascot build no diff. Step 3 grep in this plan was too broad (matches new `video-engine/voice/`): a filtered grep shows no old path |
| 3 Core catalog + templates | done | catalog has 13 scenes |
| 4 Storyboard checker | done | after 1 rework (anchor-word cues crashed, invalid slots JSON traceback, index `file` resolved from repo root instead of `video-engine/library/`): unittest OK |
| 5 Library + batch 1 | done, 1 open item | 2026-12-18 batch 2, after 1 rework: lead `library check` → `OK: 12 tài sản`, rc=0; unittest OK; every file 48 kHz, max −3.0 dB (ffmpeg volumedetect). Added whoosh 0.45 s, typing loop 4.49 s, BGM `insistent` 128.7 s (OpenGameArt pages show CC0, lead curl), ding replaced by Kenney `bong_001` 0.12 s. impact/riser `source_url` now the original OGA pages. Unindexed `bgm__lofi__under-voice__v1.mp3` moved to `out/candidates/`. Open: Kenney license (click/pop/ding/buzz) not read: kenney.nl returns an error page to curl, Q to check in a browser. Candidate `out/candidates/sfx__ui__ding-success__v2.wav` (0.29 s) for Q to compare by ear |
| 6 Kit | done | palette "night" + channel layout tokens in `_kit/kit.css` (content x120 w840, y240 h1140; captions y1400 h120); captions active word accent |
| 7 frame_check | done | after 2 reworks (background hard-coded black; captions counted as motion; bounding-box coverage fooled): 32 tests OK; draft Java #000 exits 1 with the spec §1 defects |
| 8a title/hook/summary/cta | done (Q approved 2026-12-18) | 2026-12-18 rework 2: lead `frame_check out/gallery.mp4` → only `[16s–21s] coverage duoi 0.60 qua 3s` (diagram), rc=1; no blank frame. By eye at 6 s: title, hook, summary pass. cta: subline touches the second kicker, "Học tiếp" and "Bài tiếp" repeat, empty band inside the card |
| 8b diagram/analogy | done (Q approved 2026-12-18; analogy kicker "VÍ DỤ", not "VÍ VON") | analogy shows one large box + label illustration (pass by eye). diagram: chain builds top-down, lower half empty 16–21 s (coverage < 0.60). Rework 3: lead `frame_check` → `OK: 48 khung, không lỗi`, rc=0; `hyperframes check` passed; all nodes placed from frame 0 muted, lit in order; cta one kicker, one headline, lesson name, one footer. Badge fix: lead `frame_check` rc=0, badge "04" readable (night on accent) |
| 8c code/mistake/compare | lead pass, waiting for Q by eye | 2026-12-18, worker A. Lead: `frame_check out/gallery.mp4` → `OK: 72 khung, không lỗi`, rc=0; demos run on OpenJDK 21 (`Wrong.java` → `ArrayIndexOutOfBoundsException: Index 3 out of bounds for length 3`). compare rework 1: real code per side (both demos print `Hello`), verdict line last, same icon tint; `frame_check` → `OK: 72 khung, không lỗi`, rc=0 |
| 8d terminal/stat/react, 8e formula/scene-3d spec | lead pass; gallery mount in progress (worker A) | 2026-12-18. stat: worker B failed twice, rebuilt by worker A (frame_check `OK: 80 khung`, rc=0; bars on one baseline, Vietnamese number format, source line, slot `stat.source` added). terminal: worker B failed (collapsed code, off-palette `#3a3a50`), rebuilt by a sonnet subagent in `out/preview-terminal/` (real `javac`/`java` output, syntax colors; frame_check rc=0). react (new, Q decision): sonnet subagent in `out/preview-react/`, card-strong stage, pose matches caption (no full-body `surprised` pose in `brand/build_mascot.py`: uses `point`); frame_check rc=0. code: VS Code syntax colors (`_kit/syntax.js`, self-check OK) and `code.output` panel (real stdout). 8e specs pass |
| 9 Scaffold + audio master | done | 2026-12-18, worker B, TDD, after 1 rework + 1 lead fix (youtube root had `data-resolution="portrait"`; now by size, asserted in test). Lead: unittest OK (52 tests); `loudness master` sine → `[DAT] I=-14.00 LUFS, TP=-13.30 dBTP` rc=0, ffmpeg ebur128 agrees; missing input → `loi: khong tim thay file dau vao`, rc=2; scaffold create/refuse/missing/unknown fmt OK; `npx hyperframes check` in a scaffolded `youtube/` → 0 errors |
| 10 Docs + voice_length_mismatch | done | 2026-12-18, worker B, TDD (`voice_length_mismatch` + `--voice`, scaffold CLI). Lead: unittest OK (57 tests); scaffold CLI missing lesson → rc=2. Acceptance: fresh sonnet agent with only `AGENTS.md` + `docs/video-workflow.md` listed every step; its 10 doc gaps (status timing, voice paths, draft render before `frame_check`, `--final`, one-format `recorded`, …) fixed by worker B; lead fixed transcribe path (`../assets/`) |
| 11 | in progress | 2026-12-18: lesson `java/core#019 hashmap` verified (run.sh PASS); TikTok storyboard written (71.5 s, 9 scenes, one code scene per Q teaser rule); NEW locker illustration being built; check_storyboard NEW-in-list bug assigned to worker B |

Decisions recorded during execution: library media files stay out of git, only metadata is committed (Q, 2026-12-18; `.gitignore` updated); channel 9:16 layout and palette "night"
(spec §5.3, `docs/video-style.md`); beats from content only, one accent per
frame; avatar/mascot colors unchanged until Q decides (deferred 2026-12-18).
Q, 2026-12-18 (style research `docs/specs/2026-12-18-video-style-trends.md`): channel stays faceless (no presenter, mascot is not a host); humor beats use mascot reactions, new scene `react` (catalog now 14 scenes); `code.output` slot added; YouTube and TikTok structures rebuilt in `docs/video-style.md` (hook 0–5 s / 0–3 s with no greeting, blocks diagram → code → output, react every 60–90 s, "Thử ngay" mini exercise, TikTok answers its opening question); code uses VS Code Dark Modern syntax colors (shared `_kit/syntax.js`). Todo from this: build `react` scene, `code.output` in `code`, storyboard checks for the new structure.
Q, 2026-12-18: the word "ví von" is not used on screen (use "ví dụ" and similar). Trial projects `spike-layout/`, `kit-demo/` and old renders in `out/` deleted after the gallery passed; `gallery/` is the reference project.

---

### Task 1: Clean starting point

**Files:** none created.

- [~] Step 1 (skipped, 2026-12-18): Q chose to work directly on `master`; nothing committed yet, commits wait for Q. Show Q `git status --short`. Ask Q which pending changes to commit first and how (they include Q's own edits to `AGENTS.md`, `docs/*.md`, `news/`, plus `video-engine/manim/`, `video-engine/brand/fonts/`, `tracks/java/.../video/`). Commit only what Q approves, path by path.
- [x] Step 2 (2026-12-18: Q chose current branch `master`, two OpenCode workers in parallel, lead reviews): Workspace checkpoint (global rule): show `git branch --show-current` and `git worktree list`; offer worktree / new branch / current branch; suggested branch `feat/video-framework`. Continue in Q's choice.

### Task 2: Restructure into a self-contained `video-engine/`

**Files:**
- Move (`git mv`): `voice/` → `video-engine/voice/`; `video-engine/manim/` → `video-engine/clips/manim/`; `video-engine/scenes-3d/` → `video-engine/clips/three/`; `tracks/java/L0-beginner/000-what-is-java/video/*` → `video-engine/productions/java/000-what-is-java/` (`youtube.md`, `tiktok.md`, `assets/`)
- Create: `README.md` in `video-engine/` and each of `productions/ scenes/ library/ brand/ clips/ voice/ tools/ schema/ templates/` (one line each: job + who writes there)
- Modify: `AGENTS.md` (Layout block, Installed tools paths, Lesson rules: scripts live in `video-engine/productions/`), `README.md` (layout lines 46–48), `templates/lesson.md` (`scene3d` comment → `video-engine/clips/three/`), `docs/video-workflow.md`, `docs/video-style.md`, `voice/tts.py` docstring (`from video-engine/voice/`), `.gitignore` (`voice/models/` → `video-engine/voice/models/`)

- [x] Step 1: Before moving, record baselines: `python3 video-engine/brand/build_mascot.py && git status --short video-engine/brand` (expect no diff) and `(cd voice && uv run python tts.py --help)` (expect usage text).
- [x] Step 2: `git mv` each path above; move untracked files (`.wav`, `uv.lock` if untracked) with `mv`.
- [x] Step 3: Update every reference. Check: `grep -rnE "(^|[^-])voice/|video-engine/manim|scenes-3d|/video/(youtube|tiktok|assets)" --include=*.md --include=*.py --include=*.json --include=.gitignore . | grep -v -E "^\./(\.claude|news/|docs/specs/)"` prints nothing.
- [x] Step 4: Re-run baselines from new places: `python3 video-engine/brand/build_mascot.py` (no diff), `(cd video-engine/voice && uv sync && uv run python tts.py --help)` (usage text), `(cd video-engine/clips/manim && uv run manim checkhealth)` (manim PASSED, latex FAILED as before).
- [ ] Step 5: `find tracks -path '*/video*'` prints nothing. Commit when Q asks.

### Task 3: Engine-neutral core (catalog + templates)

**Files:**
- Create: `video-engine/schema/scene-catalog.json`, `video-engine/schema/README.md` (format version, how to add a scene type), `video-engine/templates/storyboard.md`, `video-engine/templates/scene-spec.md`

**Interfaces:**
- Produces `scene-catalog.json`, version 1:
  ```json
  {"version": 1,
   "formats": {"tiktok": {"width": 1080, "height": 1920, "scene_s": [6, 12], "max_still_s": 3},
               "youtube": {"width": 1920, "height": 1080, "scene_s": [10, 25], "max_still_s": 4}},
   "scenes": {"code": {"engine": "hyperframes", "levels": ["L1","L2","L3","L4"],
              "slots": [{"name": "code.file", "type": "path", "required": true},
                        {"name": "code.highlight", "type": "ranges", "required": true},
                        {"name": "code.lang", "type": "enum", "options": ["java","python","javascript","sql","bash"], "required": true}]}}}
  ```
  Slot `type` ∈ `text`, `number`, `path` (repo-relative file), `asset` (library id), `asset[]`, `ranges` (`"3-5,9"`), `enum`, `json` (list/object for `nodes[]`, `edges[]`, `points[]`). `levels` lists levels allowed to use the scene (L0 excludes `code`, `terminal`, `mistake`).
- Produces storyboard format = HyperFrames `STORYBOARD.md` (`.claude/skills/hyperframes/references/storyboard-format.md`) with frontmatter keys `format` (`tiktok`|`youtube`), `lesson` (path to `lesson.md`), `level`, `catalog_version: 1`, and per-scene bullet keys: `type` (catalog id), `duration` (`8s`), `transition_in`, `voiceover`, `slots` (one-line JSON object, slot name → value; library ids or `NEW:<description>`), `beats` (`"anchor word" → change; …`), `sound` (cue list: `sfx-id @ "anchor word"`; …).

- [x] Step 1: Write `scene-catalog.json` with all 13 scene types from spec §5.2: slots, engine, levels.
- [x] Step 2: Write `templates/storyboard.md`: frontmatter + two example scenes (`hook`, `code`) + section `## Build list` (all `NEW:` entries) + section `## Sound cue sheet` (`# | source id | description | go (anchor) | end | notes`).
- [x] Step 3: Write `templates/scene-spec.md` headings: Purpose, Slots (from catalog), Layout 9:16, Layout 16:9, Beats, In/Out motion, Default transition, SFX points, Duration, beginner vs tech.
- [x] Step 4: Check: `python3 -c "import json;c=json.load(open('video-engine/schema/scene-catalog.json'));assert len(c['scenes'])==13"` exits 0.

### Task 4: Storyboard checker (TDD)

**Files:**
- Create: `video-engine/tools/pyproject.toml` (name `video-tools`, `requires-python >=3.12`, no dependencies), `video-engine/tools/video_tools/storyboard.py`, `video-engine/tools/video_tools/check_storyboard.py`, `video-engine/tools/tests/test_check_storyboard.py`, `video-engine/tools/tests/fixtures/` (tiny catalog, tiny `index.json`, storyboards)

**Interfaces:**
- Produces `parse_storyboard(path: Path) -> Storyboard` with `Storyboard(globals: dict, scenes: list[Scene])`, `Scene(number: int, title: str, type: str, duration_s: float, slots: dict, beats: list[str], sound: list[str])`.
- Produces `check_storyboard(sb: Storyboard, catalog: dict, index: dict, repo_root: Path, final: bool) -> list[Issue]`, `Issue(level: "error"|"warning", scene: int|None, code: str, message: str)`.
- CLI: `uv run python -m video_tools.check_storyboard <STORYBOARD.md> [--final]`, exit 1 if any error.

- [x] Step 1: Write failing tests, one per issue code, each asserting the code appears exactly once:
  `unknown_scene_type`, `scene_not_allowed_for_level` (L0 + `code`), `missing_required_slot`, `unknown_asset_id`, `asset_file_missing` (in index, file absent), `asset_not_monetizable` (`monetized_ok: false`), `asset_deprecated`, `new_asset_pending` (warning; error with `final=True`), `path_slot_missing_file`, `scene_duration_out_of_range` (TikTok 14s), `sfx_too_dense` (two cues < 4 s apart, using cumulative scene starts and the scene's own offset when given), `empty_storyboard`. Plus `test_valid_storyboard_has_no_issues`.
- [x] Step 2: Run `cd video-engine/tools && uv run python -m unittest -v`. Expected: FAIL (module not found).
- [x] Step 3: Implement `storyboard.py` (frontmatter + `## Scene|Frame N — Title` + `- key: value`; `slots` parsed with `json.loads`) and `check_storyboard.py`.
- [x] Step 4: Run the tests. Expected: all PASS.
- [ ] Step 5: Commit when Q asks.

### Task 5: Library and its validator, first asset batch

**Files:**
- Create: `video-engine/library/{index.json,credits.md,CHANGELOG.md}`, folders `sfx/ bgm/ icons/tech/ icons/ui/ illustrations/ photos/ clips/ archive/`
- Create: `video-engine/tools/video_tools/library.py`, `video-engine/tools/tests/test_library.py`

**Interfaces:**
- `index.json`: `{"version": 1, "assets": [ {id, type, subtype, tags, file, license, license_url, source, source_url, attribution_required, attribution_text, monetized_ok, offline_ok, first_used_lesson, last_verified, status} ]}`; `status` ∈ `active`, `deprecated`; `one-off` is a tag.
- Produces `validate_index(index: dict, library_root: Path) -> list[Issue]` (same `Issue` as Task 4) and CLI `uv run python -m video_tools.library check`.

- [ ] Step 1: Failing tests: `bad_id_format`, `duplicate_id`, `id_file_mismatch` (id ≠ file stem), `missing_field`, `file_missing`, `attribution_without_credit` (attribution_required but id absent from `credits.md`), `test_valid_index`.
- [ ] Step 2: Run tests, expect FAIL; implement; run, expect PASS.
- [ ] Step 3: Download batch 1, checking each license page at download time: SFX for every event in spec §5.4 (whoosh, pop, riser, impact, ding, buzz, typing, click) preferring Kenney CC0; one CC0 BGM without lyrics; Devicon SVG logos for `java`, `python`, `nodejs` and the trial lesson's tech. Sources and rules: `docs/specs/2026-12-17-asset-sources.md` (do not copy its "(chưa xác minh)" licenses, verify each). Trim/convert SFX with FFmpeg to `.wav` 48 kHz.
- [ ] Step 4: `uv run python -m video_tools.library check` exits 0.
- [ ] Step 5: Commit when Q asks.

### Task 6: HyperFrames kit (`scenes/hyperframes/_kit/`)

**Files:**
- Create: `video-engine/scenes/hyperframes/_kit/kit.css` (`@font-face` for the three fonts with paths `assets/fonts/…`, color tokens from `docs/video-style.md`, `.safe` box for 1080×1920 safe zone, `.caption-band`, `.kicker` with SVG ✱), `_kit/transitions.js` (`fadeThrough(tl, outSel, inSel, at)`, `slideIn(tl, sel, at, dir)`, `whipPanCut(tl, outSel, inSel, at)`; GSAP `fromTo` only), `_kit/captions.html` (captions sub-composition: reads word timings from a `captions` JSON variable, pages of 3–5 words, active word coral), `_kit/README.md` (how a production copies the kit)
- Create: `video-engine/scenes/hyperframes/kit-demo/` (HyperFrames project via `npx hyperframes init kit-demo --skip-skills --skill=hyperframes`, mounting the kit with text `Ừ, ăn đơn giản` and a 3-word caption sample)

- [x] Step 1: Build kit and demo.
- [x] Step 2: `cd video-engine/scenes/hyperframes/kit-demo && npx hyperframes check --json`: zero errors, no `outside_safe_zone`.
- [x] Step 3: `npx hyperframes snapshot --at 1` and look at it: diacritics correct, kicker visible, caption inside band.
- [ ] Step 4: Commit when Q asks.

### Task 7: Frame check tool (TDD)

**Files:**
- Create: `video-engine/tools/video_tools/frame_check.py`, `video-engine/tools/tests/test_frame_check.py`

**Interfaces:**
- Produces `measure(gray: bytes, width: int, height: int, bg: int) -> FrameStats(blank: bool, coverage: float)`: `blank` when ≥ 99% of pixels are within ±6 of `bg`; `coverage` = bounding box of non-background pixels (±6) inside the safe zone, divided by safe-zone area.
- CLI: `uv run python -m video_tools.frame_check <video.mp4> --format tiktok [--every 1]` extracts gray frames with `ffmpeg -f rawvideo -pix_fmt gray`, prints per-second stats, exit 1 when any frame is blank, frame 0 is blank, or a scene's max coverage < 0.60, or any run of identical frames (mean abs diff < 1) lasts > `max_still_s`.

- [x] Step 1: Failing tests on synthetic byte buffers: `test_blank_frame`, `test_full_coverage`, `test_small_box_coverage_below_threshold`, `test_content_outside_safe_zone_not_counted`, `test_still_run_detected`.
- [x] Step 2: Run, expect FAIL; implement; run, expect PASS.
- [x] Step 3: Run the CLI on `video-engine/out/java-000-tiktok-draft.mp4` (if present). Expected: exit 1, reporting the low-coverage and still stretches listed in spec §1. Record the output in the task report.

### Task 8: 9:16 scene templates

One sub-task per group; each produces, per scene id: `video-engine/scenes/<id>/spec.md` (from `templates/scene-spec.md`) and `video-engine/scenes/hyperframes/<id>/<id>.html` (sub-composition; every catalog slot declared as a composition variable with the slot name, `.` replaced by `-`; `json`/`ranges`/`asset[]` slots as `string` holding JSON, read once via `window.__hyperframes.getVariables()`), plus a mount in `video-engine/scenes/hyperframes/gallery/` (one HyperFrames project showing every scene with Vietnamese demo values).

Groups (each a reviewable task, in this order):
- 8a `title`, `hook`, `summary`, `cta` (registry starting points: `hw-title`, `code-slice-hero`, `logo-outro`; saved into the repo, source noted in `spec.md`)
- 8b `diagram`, `analogy` (self-built SVG + GSAP DrawSVG/MotionPath; `diagram` takes `nodes[]`, `edges[]`, `reveal` order tied to beats; vertical stacking)
- 8c `code`, `mistake`, `compare` (self-built 9:16 code panel, JetBrains Mono ≥ 28 px, max lines per page fixed in `spec.md`, line/block reveal and highlight; `mistake` = wrong → error → fix; `compare` from `comparison-split`, stacked top/bottom)
- 8d `terminal`, `stat` (`code-terminal-run` style with real stdout passed as slot text; `data-chart` / big number)
- 8e `formula`, `scene-3d`: `spec.md` only, engine `manim` / `three`, how the clip is mounted (`<video muted>` layer, `.mov` alpha).

For each group:
- [ ] Step 1: Build templates + gallery mounts.
- [ ] Step 2: `npx hyperframes check --json` in `gallery/`: zero errors.
- [ ] Step 3: Render gallery and run `uv run python -m video_tools.frame_check <gallery.mp4> --format tiktok`: exit 0.
- [ ] Step 4: Q looks at the snapshots of the group and approves or asks changes.
- [ ] Step 5: Commit when Q asks.

### Task 9: Production scaffold and audio master

**Files:**
- Create: `video-engine/tools/video_tools/scaffold.py`, `video-engine/tools/video_tools/loudness.py`, tests `test_scaffold.py`, `test_loudness.py`

**Interfaces:**
- `scaffold(track: str, slug: str, fmt: str, repo_root: Path) -> Path`: creates `video-engine/productions/<track>/<slug>/` with `STORYBOARD.md` (from template, `lesson` path filled when `tracks/<track>/*/<slug>/lesson.md` exists, else error), and `<fmt>/` = HyperFrames project with `_kit` and every `scenes/hyperframes/<id>/` copied, fonts copied to `assets/fonts/`. Refuses to overwrite an existing folder.
- `measure_loudness(path: Path) -> Loudness(i_lufs: float, tp_dbtp: float)` via `ffmpeg -af ebur128=peak=true`; `master(src: Path, dst: Path) -> Loudness` via two-pass `loudnorm=I=-14:TP=-1.5:LRA=11`; CLI `uv run python -m video_tools.loudness master <in> <out>` exits 1 if result outside −14 ± 1 or TP > −1.5.

- [ ] Step 1: Failing tests: `test_scaffold_creates_layout`, `test_scaffold_refuses_overwrite`, `test_scaffold_unknown_lesson`, `test_master_hits_target` (input: `ffmpeg -f lavfi -i sine=f=440:d=5` at −30 LUFS), `test_measure_reports_peak`.
- [ ] Step 2: Run, expect FAIL; implement; run, expect PASS.
- [ ] Step 3: Commit when Q asks.

### Task 10: Docs for the new workflow

**Files:**
- Modify: `docs/video-workflow.md` (steps: lesson verified → scaffold → STORYBOARD.md + build list → `check_storyboard` → Q review → build list into library → voice (`video-engine/voice/`) → transcribe → fill scenes → `check` → `frame_check` → master → Q preview → render), `docs/video-style.md` (point layout/sound rules to `video-engine/scenes/*/spec.md` and spec §5.3–5.4 instead of duplicating), `AGENTS.md` (Video pipeline section: compositor + clip generators, engine per scene type)
- Add to `check_storyboard`: warning `voice_length_mismatch` when storyboard total differs from the voice WAV duration (`ffprobe`) by > 10% (test first, same pattern as Task 4).

- [ ] Step 1: Write the test for `voice_length_mismatch`, see it fail, implement, see it pass.
- [ ] Step 2: Edit docs. Check: a fresh sonnet subagent given only `AGENTS.md` and `docs/video-workflow.md` lists the steps for a new lesson video without asking anything (acceptance 7). Report its answer.
- [ ] Step 3: Commit when Q asks.

### Task 11: Trial lesson (acceptance 6)

- [x] Step 1 (2026-12-18: Q delegated the choice; lead picked `java/core#019 hashmap`, run.sh PASS, status verified): Ask Q to pick the L1 lesson (suggest one with a short runnable program, a common mistake and an X-vs-Y, e.g. Python or Java L1). Write `lesson.md`, `quiz.md`, `code/` with tests; status `verified` only when tests pass (output quoted).
- [ ] Step 2: `scaffold`; write TikTok `STORYBOARD.md` using `hook`, `diagram` or `analogy`, `code`, `terminal`, `mistake`, `summary`, `cta`; `check_storyboard` (warnings allowed); Q reviews storyboard and build list.
- [ ] Step 3: Build every `NEW:` item into the library (index + license); `check_storyboard --final` exits 0.
- [ ] Step 4: Voice with `video-engine/voice/tts.py` (Hải Đăng, 0.8), transcribe `--model small --language vi`, fill scene variables, captions from transcript.
- [ ] Step 5: `npx hyperframes check --json` zero errors; render; `frame_check` exit 0; `loudness master` within target.
- [ ] Step 6: Q watches and judges "not monotonous". Record the numbers that needed tuning back into spec §5.3–5.4 (remove "(chưa xác minh)" where confirmed).

---

## Later plans (not in this plan)

- Phase 2: 16:9 templates for every scene, YouTube trial render.
- Phase 3: Remotion bake-off on the trial storyboard (`code`, `mistake` first); verify Remotion alpha clip export; set `engine` per scene type from results.
- Phase 4 (approach 3): generate the HyperFrames project from `STORYBOARD.md` (`scaffold` + slot filling).
- After this plan merges: rebase `feat/dsa-track` onto it (Q approves any force push).
