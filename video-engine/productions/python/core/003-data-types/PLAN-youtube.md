# PLAN: python/core 003-data-types — youtube

- Lesson: `tracks/python/core/L0-beginner/003-data-types/lesson.md`
- Format: video dài 16:9
- Kind: beginner
- Current step: 4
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
| 1 | Read the lesson, fix one main point | L | doing | 1 | `lesson.md` status `verified` | Video này giải quyết: nhận bốn kiểu cơ bản, đổi kiểu và sửa lỗi sai kiểu. |
| 2 | Split into the required segments | L | doing | 1 | 50 cảnh | không có code, terminal, mistake |
| 3 | Write the voice script `assets/voice-<fmt>.txt` | L | doing | 1 | `fill_storyboard` ước 546 s | lời đọc ở `voiceover` của storyboard; chưa sinh `assets/voice-youtube.txt` |
| 4 ⛔ | Q approves the script | Q | waiting-Q | 1 | | waiting-lead |
| 5 | Scaffold the project | W | todo | 0 | | |
| 6 | Pick a scene per segment, fill slots | L | doing | 1 | 50 cảnh, từ neo đều có trong lời đọc |  |
| 7 | Asset list: library or `NEW:` with source + licence | L | doing | 1 | chỉ SFX có sẵn trong kho | không `NEW:` |
| 8 | Layout (9:16 safe-area guideline / 16:9 `.is-wide`) | L | doing | 1 | mỗi cảnh có `layout` |  |
| 9 | Camera, transitions, SFX (no music) | L | doing | 1 | mỗi cảnh có `camera`, `transition_in`; có bảng âm thanh | không nhạc nền |
| 10 | `check_storyboard` | W | doing | 1 | `check_storyboard`: thoát 0, không in dòng nào |  |
| 11 ⛔ | Q approves the storyboard | Q | waiting-Q | 1 | | waiting-lead |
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

## Notes

- Video này giải quyết: nhận bốn kiểu cơ bản, đổi kiểu và sửa lỗi sai kiểu.
- Màu cố định: biến là nhãn vàng (`c` 6), giá trị là món đồ xanh (`c` 1), lỗi `err`, đúng `ok`.
- Hình đời thường dựng bằng `board`, không cần minh hoạ mới.
- Cách đọc ký hiệu: `42` và `"42"` → "bốn mươi hai" (nói rõ có nháy hay không); `int`, `float`, `str`, `bool`, `type` đọc như tiếng Anh; `TypeError` → "Type Error"; `ValueError` → "Value Error"; `NameError` → "Name Error"; `is_student` → "is student"; `12.5` → "mười hai chấm năm".
