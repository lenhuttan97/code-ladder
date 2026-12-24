# PLAN: python/core 018-project-contact-book — youtube

- Lesson: `tracks/python/core/L1-junior/018-project-contact-book/lesson.md`
- Format: video dài 16:9
- Kind: tech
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
| 1 | Read the lesson, fix one main point | L | doing | 1 | `lesson.md` status `verified` | Video này giải quyết: dựng sổ liên lạc, tách xử lý và giao tiếp, ba lỗi. |
| 2 | Split into the required segments | L | doing | 1 | 48 cảnh | có code, mistake |
| 3 | Write the voice script `assets/voice-<fmt>.txt` | L | doing | 1 | `fill_storyboard` ước 533 s | lời đọc ở `voiceover` của storyboard; chưa sinh `assets/voice-youtube.txt` |
| 4 ⛔ | Q approves the script | Q | waiting-Q | 1 | | waiting-lead |
| 5 | Scaffold the project | W | todo | 0 | | |
| 6 | Pick a scene per segment, fill slots | L | doing | 1 | 48 cảnh, từ neo đều có trong lời đọc |  |
| 7 | Asset list: library or `NEW:` with source + licence | L | doing | 1 | chỉ SFX có sẵn trong kho | không `NEW:` |
| 8 | Layout (9:16 safe-area guideline / 16:9 `.is-wide`) | L | doing | 1 | mỗi cảnh có `layout` |  |
| 9 | Camera, transitions, SFX (no music) | L | doing | 1 | mỗi cảnh có `camera`, `transition_in`; có bảng âm thanh | không nhạc nền |
| 10 | `check_storyboard` | W | doing | 1 | `check_storyboard`: 0 [LỖI], 2 cảnh báo code_without_output (lead chấp nhận) |  |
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

- Video này giải quyết: dựng sổ liên lạc, tách xử lý và giao tiếp, ba lỗi.
- Loại `tech`, level L1. Code và kết quả lấy từ `code/` của bài; cảnh code chỉ hiện dòng đang nói tới.
- Bản sửa vừa thẻ `mistake` và ví dụ phụ nằm ở `snippets/`, mỗi file có `.expected` khớp khi chạy `python3`.
- Bài không có code Java và Node.js nên không có cảnh so sánh ba ngôn ngữ.
- Cách đọc ký hiệu: `contacts`, `ContactError`, `isdecimal`, `del`, `elif` đọc như tiếng Anh; `add_contact` → "add contact"; `find_phone` → "find phone".
- Cảnh 11 và 16 (`contacts.py`) không có `code.output` vì file không in gì; lead chấp nhận 2 cảnh báo `code_without_output`.
