# PLAN: llm/core 006-dividing-work-with-ai — youtube

- Lesson: `tracks/llm/core/L0-beginner/006-dividing-work-with-ai/lesson.md`
- Format: video dài 16:9
- Kind: beginner
- Current step: 22
- State: in-progress   <!-- in-progress | blocked | done -->
- Updated: 2026-12-24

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
| 1 | Read the lesson, fix one main point | L | done | 1 | lesson `verified` | tách việc, hai câu hỏi, ba nhóm, việc phải tự làm |
| 2 | Split into the required segments | L | done | 1 | 53 cảnh, đủ phần bắt buộc của `beginner` | |
| 3 | Write the voice script `assets/voice-<fmt>.txt` | L | done | 1 | 2208 âm tiết, ước tính 587 s (9.8 phút) ; đã rà theo humanizer | |
| 4 ⛔ | Q approves the script | Q | done | 1 | lead duyệt theo uỷ quyền | |
| 5 | Scaffold the project | W | done | 1 | BUILD OK llm-core-006-dividing-work-with-ai-youtube | |
| 6 | Pick a scene per segment, fill slots | L | done | 1 | slot đủ | |
| 7 | Asset list: library or `NEW:` with source + licence | L | done | 1 | `library check`: OK: 28 tài sản, không lỗi | |
| 8 | Layout (9:16 safe-area guideline / 16:9 `.is-wide`) | L | done | 1 | dòng layout ở mọi cảnh | |
| 9 | Camera, transitions, SFX (no music) | L | done | 1 | drift, xfade, SFX có từ neo | |
| 10 | `check_storyboard` | W | done | 1 | `fill_storyboard` OK, `check_storyboard` 0 lỗi | |
| 11 ⛔ | Q approves the storyboard | Q | done | 1 | lead duyệt theo uỷ quyền | |
| 12 | Voice (TTS "Hải Đăng") | W | done | 1 | BUILD OK llm-core-006-dividing-work-with-ai-youtube | |
| 13 | Word timings (`transcribe`, keep old `transcript.json`) | W | done | 1 | BUILD OK llm-core-006-dividing-work-with-ai-youtube | |
| 14 | Build scenes, fill variables, captions | W | done | 1 | BUILD OK llm-core-006-dividing-work-with-ai-youtube | |
| 15 | `retime` (cut silences) | W | skipped | 1 | build_project xếp cảnh theo lời đọc, không cần retime | |
| 16 | `xfade` (crossfade every cut, once) | W | done | 1 | BUILD OK llm-core-006-dividing-work-with-ai-youtube | |
| 17 | `check` + snapshots at every cut, lead looks | W→L | done | 1 | check ok: True; người kiểm xem sheet beats | trả về 1 lần (react cảnh 21, 43 whisper nghe sai); check_storyboard 0 lỗi |
| 18 | Render raw | W | done | 1 | h264,1920,1080,579.166667 | |
| 19 | `frame_check` | W | done | 1 | OK: 579 khung, không lỗi | |
| 20 | `loudness master` → `[DAT]` | W | done | 1 | [DAT] I=-14.00 LUFS, TP=-3.40 dBTP | |
| 21 | `.srt` (long video only; short: `skipped`) | W | done | 1 | 317 cue, cue cuối 00:09:36,660 | |
| 22 ⛔ | Lead checks independently, Q reviews | L→Q | waiting-Q | 1 | I=-14.0 LUFS, TP=-3.4 dBTP; 1920×1080, 579,2 s; 7 khoảng lặng khớp 7 `hold`; 52 điểm cắt đều có tiếng; lead xem khung mỗi 5 s và 8 cảnh react | trả lại 1 lần trước render (đổi lời cảnh 21, 43) |

## Q decisions

| Date | Step | Decision |
|---|---|---|
| 2026-12-23 | 4, 11 | Lead duyệt theo uỷ quyền 2026-12-23 ("không cần hỏi lại tôi") |
