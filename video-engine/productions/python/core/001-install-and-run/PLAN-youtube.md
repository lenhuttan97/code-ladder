# PLAN: python/core 001-install-and-run — youtube

- Lesson: `tracks/python/core/L0-beginner/001-install-and-run/lesson.md`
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
| 1 | Read the lesson, fix one main point | L | doing | 1 | `lesson.md` status `verified` | Video này giải quyết: hiểu Python là gì, máy chạy nó ra sao, chạy chương trình đầu tiên và đọc hai loại lỗi. |
| 2 | Split into the required segments | L | doing | 1 | 53 cảnh | không có code, terminal, mistake |
| 3 | Write the voice script `assets/voice-<fmt>.txt` | L | doing | 1 | `fill_storyboard` ước 553 s | lời đọc ở `voiceover` của storyboard; chưa sinh `assets/voice-youtube.txt` |
| 4 ⛔ | Q approves the script | Q | waiting-Q | 1 | | waiting-lead |
| 5 | Scaffold the project | W | todo | 0 | | |
| 6 | Pick a scene per segment, fill slots | L | doing | 1 | 53 cảnh, từ neo đều có trong lời đọc |  |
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

- Video này giải quyết: hiểu Python là gì, máy chạy nó ra sao, chạy chương trình đầu tiên và đọc hai loại lỗi.
- Phiên bản Python kiểm ngày 2026-12-24: 3.15.3, phát hành 8/12/2026, khớp bài. Nguồn: https://www.python.org/downloads/ và https://peps.python.org/pep-0790/
- Step 5 (scaffold) chưa chạy: lượt này chỉ viết kịch bản.
- Hình đời thường "công thức và đầu bếp" dựng bằng `board` `flow`, không cần minh hoạ mới. Người đọc công thức gọi là "đầu bếp" theo `lesson.md` (spec ghi "thông dịch viên đọc công thức").
- Ví dụ danh thiếp dùng tên "Code Ladder" thay cho "Lan" của bài.
- Cách đọc ký hiệu:
  - `.py` → "chấm pi y" (bản dài); bản ngắn nói "file chứa code".
  - `CPython` → "C Python"; `PyPI` → "Py P I"; `REPL` → "R E P L"; `GIL` → "G I L"; `ABC` → "A B C".
  - `python3 --version` → "python ba, gạch gạch version"; `py` → "py"; `PATH` → "PATH".
  - `>>>` → "ba dấu lớn hơn"; `^` → "dấu mũ"; `;` → "dấu chấm phẩy".
  - `NameError` → "Name Error"; `SyntaxError` → "Syntax Error"; `prnt` → "prnt"; `exit()` → "lệnh exit".
  - `3.15.3` → "ba chấm mười lăm chấm ba"; `3.14` → "ba chấm mười bốn".
- Sửa theo lead 2026-12-24: bản dài bỏ cảnh mở rộng bằng C, cache bytecode, GIL, lịch sử, ABC, kiểu động, bộ nhớ; thêm ví dụ một dòng ở đầu và các lượt hỏi đáp. Bản ngắn bỏ cảnh cài đặt.
