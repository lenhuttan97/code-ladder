# PLAN: llm/core 001-what-is-generative-ai — youtube

- Lesson: `tracks/llm/core/L0-beginner/001-what-is-generative-ai/lesson.md`
- Format: video dài 16:9
- Kind: beginner
- Current step: 1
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
| 2 | Split into the required segments | L | todo | 0 | | |
| 3 | Write the voice script `assets/voice-<fmt>.txt` | L | todo | 0 | | |
| 4 ⛔ | Q approves the script | Q | todo | 0 | | |
| 5 | Scaffold the project | W | todo | 0 | | |
| 6 | Pick a scene per segment, fill slots | L | todo | 0 | | |
| 7 | Asset list: library or `NEW:` with source + licence | L | todo | 0 | | |
| 8 | Layout (9:16 safe-area guideline / 16:9 `.is-wide`) | L | todo | 0 | | |
| 9 | Camera, transitions, SFX (no music) | L | todo | 0 | | |
| 10 | `check_storyboard` | W | todo | 0 | | |
| 11 ⛔ | Q approves the storyboard | Q | todo | 0 | | |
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
| 22 ⛔ | Lead checks independently, Q reviews | L→Q | todo | 0 | | |

## Q decisions

| Date | Step | Decision |
|---|---|---|
| 2026-12-23 | 4, 11 | Lead duyệt theo uỷ quyền 2026-12-23 ("không cần hỏi lại tôi") |
