# PLAN: llm/core 002-how-llm-works — tiktok

- Lesson: `tracks/llm/core/L0-beginner/002-how-llm-works/lesson.md`
- Format: video ngắn 9:16
- Kind: beginner
- Current step: 22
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
| 1 | Read the lesson, fix one main point | L | done | 1 | lesson `verified` | AI viết từng chữ ra sao, không soạn sẵn cả câu |
| 2 | Split into the required segments | L | todo | 0 | | |
| 3 | Write the voice script `assets/voice-<fmt>.txt` | L | todo | 0 | | |
| 4 ⛔ | Q approves the script | Q | todo | 0 | | |
| 5 | Scaffold the project | W | done | 1 | `tiktok/` và STORYBOARD-tiktok.md đã có | |
| 6 | Pick a scene per segment, fill slots | L | todo | 0 | | |
| 7 | Asset list: library or `NEW:` with source + licence | L | todo | 0 | | |
| 8 | Layout (9:16 safe-area guideline / 16:9 `.is-wide`) | L | todo | 0 | | |
| 9 | Camera, transitions, SFX (no music) | L | todo | 0 | | |
| 10 | `check_storyboard` | W | todo | 0 | | |
| 11 ⛔ | Q approves the storyboard | Q | todo | 0 | | |
| 12 | Voice (TTS "Hải Đăng") | W | done | 1 | `video.sh build` ngày 2026-12-23: giọng theo dòng, 69.8 s | |
| 13 | Word timings (`transcribe`, keep old `transcript.json`) | W | done | 1 | `tiktok/assets/words.json`; khớp thấp nhất 75 % (cảnh 7) | |
| 14 | Build scenes, fill variables, captions | W | done | 1 | `video.sh build` ngày 2026-12-23: 10 cảnh, `check` ok True | |
| 15 | `retime` (cut silences) | W | done | 1 | gộp trong `build_project`; MP4 chỉ lặng ở cuối (67.28–69.80 s) | |
| 16 | `xfade` (crossfade every cut, once) | W | done | 1 | `xfade` trong `video.sh build` ngày 2026-12-23 | |
| 17 | `check` + snapshots at every cut, lead looks | W→L | done | 1 | `check ok: True`; đã xem `out/review/llm-core-002-how-llm-works-tiktok/frames` | |
| 18 | Render raw | W | done | 1 | h264,1080,1920,69.800000 | |
| 19 | `frame_check` | W | done | 1 | `OK: 70 khung, không lỗi` | |
| 20 | `loudness master` → `[DAT]` | W | done | 1 | `[DAT] I=-14.00 LUFS, TP=-3.10 dBTP` | |
| 21 | `.srt` (long video only; short: `skipped`) | W | skipped | 1 | video ngắn | |
| 22 ⛔ | Lead checks independently, Q reviews | L→Q | waiting-Q | 1 | lead đo lại 2026-12-23: 69,8 s, frame_check OK, I=-14.0 LUFS, TP=-3.1 dBTP, lặng chỉ ở cuối; đã xem khung | CTA "BẢN ĐẦY ĐỦ" |

## Q decisions

| Date | Step | Decision |
|---|---|---|
| 2026-12-23 | 4, 11 | Lead duyệt theo uỷ quyền 2026-12-23 ("không cần hỏi lại tôi") |
