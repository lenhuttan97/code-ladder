# Plan: video skills + camera, 2D/3D, leftovers

Spec: `docs/specs/2026-12-19-video-skills.md`. Branch: `master` (all video work of
2026-12-18/19 is uncommitted there; Q commits).

Owner key: L = lead (Claude Code), W1/W2 = OpenCode workers, S = Sonnet subagent
(after 3 worker failures). Lead verifies every task before ticking it.

| # | Task | Owner | Done when | Status |
|---|---|---|---|---|
| 1 | `video_tools.xfade` (crossfade every cut) | L | 5 tests pass; output equals hand-made 019 v4 | done |
| 2 | `video_tools.srt` (external subtitles) | L | 6 tests pass | done |
| 3 | `video_tools.retime` (scene length = voice + tail, voice re-cut, words shifted) | L | tests pass; reproduces YouTube v3 timeline | done (3 tests; YouTube v2 copy -> same timeline, check ok) |
| 4 | Camera: slow drift on every source scene + punch-in helper in `transitions.js`; rules in `docs/video-style.md` | L | gallery check ok; frame_check stillness warnings gone on a draft | done (drift in 11 source scenes, clip-duration driven; gallery draft frame_check `OK: 94 khung`; punch-in = guideline + registry, no helper) |
| 5 | `formula` scene: ManimCE clip (Text, no LaTeX) placed as video layer in a HyperFrames scene | W1 | scene in catalog + gallery; check ok; frame shows formula | done (`clips/manim/formula_hash_index.py` → WebM VP9 alpha; `scenes/hyperframes/formula/formula.html`; check ok 9:16 + 16:9; frames reviewed) |
| 6 | `scene-3d` scene: Three.js in-page (registry `three-orbiting-cards` / `exploded-stack` as base), seekable | L+W2 | check ok; two renders identical; frame shows 3D | done (`scenes/hyperframes/scene-3d/scene-3d.html` from registry `exploded-stack`; check ok; two snapshots md5-identical; 16:9 only, 9:16 when needed — Q) |
| 7 | Sync gallery copies with scene sources (diagram LIN_OFFSET, intro) | W1 | `diff` source vs gallery copy shows only durations | done (lead re-ran diff: empty) |
| 8 | 019 short: merge new palette into its customized scenes | S | each scene keeps its local changes; check ok | done (w2 attempt 2, `git merge-file` per scene; lead: check ok, one zoom tween per scene, frames reviewed; final render `[DAT]` -14.0/-3.9, frame_check OK) |
| 9 | 019 short CTA: "đầy đủ trong mô tả và bình luận" (TTS for the CTA line, retime) | W1 | voice says it; no "YouTube" on screen | done (w1; `grep -c YouTube` 0; lead measured -14.0/-3.9) |
| 10 | Review check layout warnings (gallery, 019 short, YouTube) | W2 | report: each warning real or false positive | done: real = 9:16 safe zone (task 13), `line_unread` last line < 2 s (task 3 `--last-tail`), `dead_stretch` (task 4); `content_overlap` during a crossfade is intended |
| 11 | Skills `video-script`, `video-storyboard`, `video-build` (tested with a subagent each) | L | spec acceptance 1–5 | done (3 skills + `templates/video-plan.md`; one Sonnet scenario test per skill, all rules held; gaps they found fixed: lengths, plan for old productions, scene-3d slot names, hook/intro transitions, words.json, index backups, [NGUONG] handling) |
| 12 | Docs: `AGENTS.md` pointer, `video-workflow.md` steps use the new tools | L | links resolve | done (AGENTS.md pointer + tool rows; video-workflow.md points to spec; video-style.md camera) |
| 13 | 9:16 safe area | Q | Q 2026-12-20: guideline only, may be broken; no mass re-layout; new scenes follow it | done (decision) |
