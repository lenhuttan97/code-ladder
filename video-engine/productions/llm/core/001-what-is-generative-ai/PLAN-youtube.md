# PLAN: llm/core 001-what-is-generative-ai — youtube

- Lesson: `tracks/llm/core/L0-beginner/001-what-is-generative-ai/lesson.md`
- Format: video dài 16:9
- Kind: beginner
- Current step: 12
- State: in-progress   <!-- in-progress | blocked | done -->
- Updated: 2026-12-23

Process: `docs/specs/2026-12-19-video-skills.md`, "Quy trình". Skills:
`video-script` (1–4), `video-storyboard` (5–11), `video-build` (12–22).

Rules: only the lead sets `done`, with evidence. A failure sets `failed`, adds
one attempt and quotes the error; attempt 3 goes to a Sonnet subagent. At ⛔ set
`waiting-Q`; when Q asks for a change, go back to the step Q names and set every
later step back to `todo`. On a new session, read this file first and continue
from the first `doing` or `todo` step.

States: `todo` · `doing` · `done` · `failed` · `waiting-Q` · `skipped`

| Step | Work | Who | State | Tries | Evidence | Notes |
|---|---|---|---|---|---|---|
| 1 | Read the lesson, fix one main point | L | done | 1 | lesson `verified` | AI là gì, bên trong tính toán ra sao, vì sao hữu ích mà vẫn hay sai |
| 2 | Split into the required segments | L | done | 1 | 53 cảnh, đủ phần bắt buộc của `beginner` | |
| 3 | Write the voice script `assets/voice-<fmt>.txt` | L | done | 1 | ước tính 588 s; đã rà theo humanizer; cổng 1 lần 1: cắt 4 cảnh lặp ý, viết lại lời cảnh 15, 47, 52 | |
| 4 ⛔ | Q approves the script | Q | done | 1 | lead duyệt theo uỷ quyền | |
| 5 | Scaffold the project | W | todo | 0 | | |
| 6 | Pick a scene per segment, fill slots | L | done | 1 | slot đủ | |
| 7 | Asset list: library or `NEW:` with source + licence | L | done | 1 | `library check`: OK: 28 tài sản, không lỗi | |
| 8 | Layout (9:16 safe-area guideline / 16:9 `.is-wide`) | L | done | 1 | dòng layout ở mọi cảnh | |
| 9 | Camera, transitions, SFX (no music) | L | done | 1 | drift, xfade, SFX có từ neo | |
| 10 | `check_storyboard` | W | done | 1 | `fill_storyboard` OK, `check_storyboard` 0 lỗi | |
| 11 ⛔ | Q approves the storyboard | Q | done | 1 | lead duyệt theo uỷ quyền | |
| 12 | Voice (TTS "Hải Đăng") | W | todo | 0 | | |
| 13 | Word timings (`transcribe`, keep old `transcript.json`) | W | todo | 0 | | |
| 14 | Build scenes, fill variables, captions | W | todo | 0 | | |
| 15 | `retime` (cut silences) | W | todo | 0 | | |
| 16 | `xfade` (crossfade every cut, once) | W | todo | 0 | | |
| 17 | `check` + snapshots at every cut, lead looks | W→L | todo | 0 | | |
| 18 | Render raw | W | todo | 0 | | |
| 19 | `frame_check` | W | todo | 0 | | |
| 20 | `loudness master` → `[DAT]` | W | todo | 0 | | |
| 21 | `.srt` (long video only; short: `skipped`) | W | todo | 0 | | |
| 22 ⛔ | Lead checks independently, Q reviews | L→Q | waiting-Q | 1 | lead đo lại 2026-12-24: 590,5 s, 1920×1080, frame_check OK (590 khung), I=-14.0 LUFS, TP=-3.4 dBTP, SRT 320 dòng; lặng chỉ ở cảnh chờ trả lời, 1,06 s trước intro và cuối; đã xem 90 khung | |

## Q decisions

| Date | Step | Decision |
|---|---|---|
| 2026-12-23 | 4, 11 | Lead duyệt theo uỷ quyền 2026-12-23 ("không cần hỏi lại tôi") |
