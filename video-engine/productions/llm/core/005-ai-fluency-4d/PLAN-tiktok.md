# PLAN: llm/core 005-ai-fluency-4d — tiktok

- Lesson: `tracks/llm/core/L0-beginner/005-ai-fluency-4d/lesson.md`
- Format: video ngắn 9:16
- Kind: beginner
- Current step: 12
- State: in-progress   <!-- in-progress | blocked | done -->
- Updated: 2026-12-23
- Bản quyền: diễn giải AI Fluency (R. Dakan, J. Feller, Anthropic), CC BY-NC-SA 4.0. Video **không bật kiếm tiền**, giữ cùng giấy phép, dòng ghi công ở cảnh tóm tắt và trong mô tả.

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
| 1 | Read the lesson, fix one main point | L | done | 1 | lesson `verified` | giỏi prompt mới là một phần tư của giỏi dùng AI |
| 2 | Split into the required segments | L | done | 1 | 10 cảnh, đủ phần bắt buộc của `beginner` | |
| 3 | Write the voice script `assets/voice-<fmt>.txt` | L | done | 1 | 232 âm tiết; đã rà theo humanizer | |
| 4 ⛔ | Q approves the script | Q | done | 1 | lead duyệt theo uỷ quyền | |
| 5 | Scaffold the project | W | done | 1 | `tiktok/` đã scaffold | |
| 6 | Pick a scene per segment, fill slots | L | done | 1 | slot đủ | |
| 7 | Asset list: library or `NEW:` with source + licence | L | done | 1 | `library check`: OK: 28 tài sản, không lỗi | |
| 8 | Layout (9:16 safe-area guideline / 16:9 `.is-wide`) | L | done | 1 | dòng layout ở mọi cảnh | |
| 9 | Camera, transitions, SFX (no music) | L | done | 1 | drift, xfade, SFX có từ neo | |
| 10 | `check_storyboard` | W | done | 1 | `fill_storyboard` OK, `check_storyboard` 0 lỗi | |
| 11 ⛔ | Q approves the storyboard | Q | done | 1 | lead duyệt theo uỷ quyền | |
| 12 | Voice (TTS "Hải Đăng") | W | done | 1 | `video.sh build` 2026-12-23: giọng theo dòng, 63.2 s | |
| 13 | Word timings (`transcribe`, keep old `transcript.json`) | W | done | 1 | `tiktok/assets/words.json` | |
| 14 | Build scenes, fill variables, captions | W | done | 1 | `video.sh build` 2026-12-23: 10 cảnh | |
| 15 | `retime` (cut silences) | W | done | 1 | gộp trong `build_project`; MP4 chỉ lặng ở cuối (60.68-63.21 s) | |
| 16 | `xfade` (crossfade every cut, once) | W | done | 1 | `xfade` trong `video.sh build` 2026-12-23 | |
| 17 | `check` + snapshots at every cut, lead looks | W→L | done | 1 | `check ok: True`; đã xem `out/review/llm-core-005-ai-fluency-4d-tiktok/frames` | |
| 18 | Render raw | W | done | 1 | h264,1080,1920,63.2 | |
| 19 | `frame_check` | W | done | 1 | `OK: 63 khung, không lỗi` | |
| 20 | `loudness master` → `[DAT]` | W | done | 1 | `[DAT] I=-14.0 LUFS, TP=-4.1 dBTP` | |
| 21 | `.srt` (long video only; short: `skipped`) | W | skipped | 1 | video ngắn | |
| 22 ⛔ | Lead checks independently, Q reviews | L→Q | waiting-Q | 1 | lead đo lại 2026-12-24: 63,2 s, frame_check OK (63 khung), I=-14.0 LUFS, TP=-4.1 dBTP, lặng chỉ ở cuối; đã xem khung | |

## Q decisions

| Date | Step | Decision |
|---|---|---|
| 2026-12-23 | 4, 11 | Lead duyệt theo uỷ quyền 2026-12-23 ("không cần hỏi lại tôi") |
