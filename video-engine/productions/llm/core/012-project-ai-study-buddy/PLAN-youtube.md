# PLAN: llm/core 012-project-ai-study-buddy — youtube

- Lesson: `tracks/llm/core/L0-beginner/012-project-ai-study-buddy/lesson.md`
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
| 1 | Read the lesson, fix one main point | L | done | 1 | `lesson.md` status `verified` | Video này giải quyết: học trọn một chủ đề nhỏ cùng chatbot qua năm chặng và làm ra nhật ký học. |
| 2 | Split into the required segments | L | done | 1 | 45 cảnh: hook, title, intro, board, react, analogy, cta | mỗi cảnh một ý; không có code, terminal, mistake |
| 3 | Write the voice script `assets/voice-<fmt>.txt` | L | done | 1 | 2160 âm tiết, ước tính 557 s (9.3 phút) | lời đọc nằm ở `voiceover` của storyboard; công cụ sinh `assets/voice-youtube.txt`; đã rà theo `humanizer` |
| 4 ⛔ | Q approves the script | Q | done | 1 | xem "Q decisions" |  |
| 5 | Scaffold the project | W | done | 1 | BUILD OK llm-core-012-project-ai-study-buddy-youtube | chờ lead sửa xong `scaffold` |
| 6 | Pick a scene per segment, fill slots | L | done | 1 | mỗi dòng lời một cảnh, slot điền đủ | từ neo `at` đã soát: có nguyên văn, đúng thứ tự |
| 7 | Asset list: library or `NEW:` with source + licence | L | done | 1 | 1 minh hoạ tự vẽ, SFX có sẵn trong kho |  |
| 8 | Layout (9:16 safe-area guideline / 16:9 `.is-wide`) | L | done | 1 | mỗi cảnh có dòng `layout` |  |
| 9 | Camera, transitions, SFX (no music) | L | done | 1 | mỗi cảnh có `camera`, `transition_in`; có bảng âm thanh | không nhạc nền |
| 10 | `check_storyboard` | W | done | 1 | `check_storyboard`: thoát mã 0, 0 lỗi, 0 cảnh báo | |
| 11 ⛔ | Q approves the storyboard | Q | done | 1 | xem "Q decisions" |  |
| 12 | Voice (TTS "Hải Đăng") | W | done | 1 | BUILD OK llm-core-012-project-ai-study-buddy-youtube | |
| 13 | Word timings (`transcribe`, keep old `transcript.json`) | W | done | 1 | BUILD OK llm-core-012-project-ai-study-buddy-youtube | |
| 14 | Build scenes, fill variables, captions | W | done | 1 | BUILD OK llm-core-012-project-ai-study-buddy-youtube | |
| 15 | `retime` (cut silences) | W | skipped | 1 | build_project xếp cảnh theo lời đọc, không cần retime | |
| 16 | `xfade` (crossfade every cut, once) | W | done | 1 | BUILD OK llm-core-012-project-ai-study-buddy-youtube | |
| 17 | `check` + snapshots at every cut, lead looks | W→L | done | 1 | check ok: True; người kiểm xem sheet beats | trả về 0 lần; check_storyboard 0 lỗi |
| 18 | Render raw | W | done | 1 | h264,1920,1080,556.366667 | |
| 19 | `frame_check` | W | done | 1 | OK: 556 khung, không lỗi | |
| 20 | `loudness master` → `[DAT]` | W | done | 1 | [DAT] I=-14.00 LUFS, TP=-1.80 dBTP | |
| 21 | `.srt` (long video only; short: `skipped`) | W | done | 1 | 323 cue, cue cuối 00:09:13,800 | |
| 22 ⛔ | Lead checks independently, Q reviews | L→Q | waiting-Q | 1 | I=-14.0 LUFS, TP=-1.8 dBTP; 1920×1080, 556,4 s; 4 khoảng lặng khớp 4 `hold`; 44 điểm cắt đều có tiếng; lead xem khung mỗi 5 s và 7 cảnh react | cảnh 10 dựng lại để che đáp án; whisper bỏ sót vài câu, cắt riêng nghe lại đủ |

## Q decisions

| Date | Step | Decision |
|---|---|---|
| 2026-12-23 | 4 | lead duyệt theo uỷ quyền 2026-12-23 |
| 2026-12-23 | 11 | lead duyệt theo uỷ quyền 2026-12-23 |

## Notes

- Chọn hình (antialgorithm): bỏ hình mặc định là bóng đèn sáng; dùng sách đã đóng, vì chặng năm là nhớ lại khi không nhìn.
- Hình `closed-book`: hình đời thường của spec là đóng sách rồi kể lại.
- Người học trong ví dụ mẫu (xưng "tôi" trong bài) được gọi là Code Ladder, theo yêu cầu của Q về mascot.
