# Plan: video L0 llm/core

Spec: `docs/specs/2026-12-23-l0-videos-llm.md`, khung chung
`docs/specs/2026-12-23-l0-videos-design.md`. Làm trên `master`. Plan này chạy **trước** ba track còn lại.

## Phân công (Q, 2026-12-23, lượt 2)

Q chọn làm tiếp ngay trên `master`, checkout chính (worktree cũ đã xoá).

| Ai | Việc |
|---|---|
| Lead (đạo diễn) | lời đọc, storyboard, minh hoạ, tiêu chí đạt; duyệt cuối; commit |
| `sonnet-1` | giao việc và kiểm hai worker theo `video-engine/tools/REVIEWER.md` |
| 2 worker OpenCode | dựng và render theo `video-engine/tools/WORKER.md`, mỗi lúc một video |

Thứ tự: xong cả hai bản của một bài rồi tới bài sau. Worker rảnh được dựng trước
video của bài kế; render và duyệt đi theo thứ tự bài.

## Xong một video thì đưa vào `master` ngay (Q, 2026-12-23)

Một video xong khi Step 12–21 đạt và lead đã kiểm độc lập (phần đầu Step 22).

1. `git add` từng đường dẫn của video đó (thư mục production, mục mới trong
   `library/index.json`, `INDEX.md`, plan này), commit thẳng trên `master`:
   `feat(video): add llm/core <nnn> <short|long> video`.
2. MP4 và SRT nằm ở `video-engine/out/llm/L0-beginner/` (không vào git). Không push.

## Quy ước storyboard của đợt này

- Nguồn duy nhất là `STORYBOARD-<fmt>.md` trong thư mục production; công cụ sinh
  `assets/voice-<fmt>.txt` và `index.html` từ đó. Không sửa tay hai thứ này.
- Khung file: `video-engine/templates/storyboard.md`. Slot của cảnh nhiều mục:
  `video-engine/scenes/board/spec.md`. `slots` là JSON trên **một dòng**.
- Giọng đọc khoảng 4,4 âm tiết mỗi giây (đo trên giọng thật). Video ngắn: mỗi cảnh
  6–12 s. Video dài: mỗi cảnh 10–25 s (41–106 âm tiết). `hook`, `react`, `intro`
  được ngắn hơn; `react` tối đa 3 s (dưới 9 âm tiết).
- Chỉ cần viết `type`, `voiceover`, `slots`; `video_tools.fill_storyboard` điền phần còn
  lại, ước độ dài và kiểm từ neo. Công cụ ghi lại `duration` thật sau khi thu giọng. `intro` không có `voiceover`: 1,5 s (`short`) hoặc 3,6 s (`long`).
- Video ngắn: `hook` → `intro` short → 5–9 cảnh → `cta`, tổng 60–180 s.
  Video dài: `hook` → `title` → `intro` long → các khối → `cta`, tổng 10–15 phút
  (khoảng 2.450–3.600 âm tiết), tối thiểu 8 phút. Một `react` mỗi 60–110 s.
- Cảnh nhiều mục ở cả hai định dạng dùng `board`. `compare`, `stat`, `summary`,
  `diagram` cũ chỉ dùng cho 9:16. `hook`, `title`, `analogy`, `react`, `cta` dùng
  được cả hai.
- Số trong lời đọc viết bằng chữ ("bốn mươi lăm phần trăm"); trên hình viết số.

## Phần A: công cụ

- [x] A1. Baseline: 105 test, 1 test đỏ có sẵn (thiếu file nhạc nền trên máy).
- [x] A2. `scaffold`: định dạng thứ hai, `STORYBOARD-<fmt>.md` (test trước).
- [x] A3. `tts.py --lines`: mỗi dòng một wav, giữ lại dòng không đổi.
- [x] A4. Cảnh `board` cho 9:16 và 16:9, vào `scene-catalog.json`.
- [x] A5. `react`, `cta`: bố cục 16:9.
- [x] A6. `video_tools.build_project` (test trước): giọng, mốc từ, `index.html`.
- [x] A7. Cập nhật skill, `AGENTS.md`, `docs/video-workflow.md` theo công cụ mới.

- [x] A8. `fill_storyboard` (test trước), `video.sh build|render`, `WORKER.md`, `REVIEWER.md`.

## Phần B: video thử

- [x] B1. Bài 001 bản ngắn, đủ 22 step, lead xem ảnh khung. Sửa cảnh nếu cần.
- [x] B2. Bài 001 bản dài.

## Phần C: các bài 002–012

Mỗi bài: lời đọc → storyboard → giọng → dựng → kiểm → render → master, bản ngắn
rồi bản dài.

## Lưu ý khi dựng

- Hình SVG và file âm thanh trong `library/` không vào git; bản gốc nằm trên máy.
- Cảnh `react` 9:16: câu hai dòng chạm mép dưới thẻ, giữ `react.caption` trong một
  dòng (khoảng 20 ký tự).
- Mỗi video: `./video.sh build …`, người kiểm xem ảnh, rồi `./video.sh render …`.

## Tiến độ

| Bài | Ngắn | Dài | Bằng chứng |
|---|---|---|---|
| 001 what-is-generative-ai | xong, chờ Q xem | **xong**, 575.2 s, -14.0 LUFS, -3.7 dBTP, lead duyệt 2026-12-26, chờ Q | ngắn: 68,4 s, 1080×1920, `OK: 68 khung, không lỗi`, `[DAT] I=-14.00 LUFS, TP=-2.80 dBTP` |
| 002 how-llm-works | xong, chờ Q xem | **xong**, 566.9 s, -14.0 LUFS, -3.4 dBTP, lead duyệt 2026-12-26, chờ Q | ngắn: 69,8 s, `OK: 70 khung, không lỗi`, I=-14.0 LUFS, TP=-3.1 dBTP; dài: 585,9 s, `OK: 586 khung, không lỗi`, I=-14.0 LUFS, TP=-3.6 dBTP, có `.srt` |
| 003 llm-limits | xong, chờ Q xem | **xong**, 573.1 s, -14.0 LUFS, -3.3 dBTP, lead duyệt 2026-12-26, chờ Q | ngắn: 65,0 s, `OK: 65 khung, không lỗi`, I=-14.0 LUFS, TP=-4.0 dBTP; dài: 588,0 s, `OK: 588 khung, không lỗi`, I=-14.0 LUFS, TP=-3.3 dBTP, có `.srt` |
| 004 choosing-ai-tools | xong, chờ Q xem | **xong**, 590.0 s, -14.0 LUFS, -3.9 dBTP, lead duyệt 2026-12-26, chờ Q | ngắn: 62,0 s, `OK: 62 khung, không lỗi`, I=-14.0 LUFS, TP=-3.0 dBTP; dài: 597,5 s, `OK: 598 khung, không lỗi`, I=-14.0 LUFS, TP=-3.7 dBTP, có `.srt` |
| 005 ai-fluency-4d | xong, chờ Q xem | **xong**, 576.4 s, -14.0 LUFS, -3.6 dBTP, lead duyệt 2026-12-26, chờ Q | ngắn: 63,2 s, `OK: 63 khung, không lỗi`, I=-14.0 LUFS, TP=-4.1 dBTP; dài: 593,6 s, `OK: 594 khung, không lỗi`, I=-14.0 LUFS, TP=-3.3 dBTP, có `.srt` |
| 006 dividing-work-with-ai | xong, chờ Q xem | **xong**, 587.1 s, -14.0 LUFS, -4.0 dBTP, lead duyệt 2026-12-26, chờ Q | ngắn: 69,5 s, `OK: 69 khung, không lỗi`, I=-14.0 LUFS, TP=-3.7 dBTP; dài: 579,2 s, `OK: 579 khung, không lỗi`, I=-14.0 LUFS, TP=-3.4 dBTP, có `.srt` |
| 007 writing-prompts | xong, chờ Q xem | **xong**, 554.4 s, -14.0 LUFS, -3.9 dBTP, lead duyệt 2026-12-26, chờ Q | ngắn: 68,9 s, `OK: 69 khung, không lỗi`, I=-14.0 LUFS, TP=-3.9 dBTP; dài: 574,1 s, `OK: 574 khung, không lỗi`, I=-14.0 LUFS, TP=-3.7 dBTP, có `.srt` |
| 008 checking-ai-answers | xong, chờ Q xem | **xong**, 564.1 s, -14.0 LUFS, -4.0 dBTP, lead duyệt 2026-12-26, chờ Q | ngắn: 64,6 s, `OK: 65 khung, không lỗi`, I=-14.0 LUFS, TP=-3.7 dBTP; dài: 566,1 s, `OK: 566 khung, không lỗi`, I=-14.0 LUFS, TP=-2.9 dBTP, có `.srt` |
| 009 responsible-ai-use | **xong**, 67.1 s, -14.0 LUFS, -4.2 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 554.0 s, -14.0 LUFS, -4.1 dBTP, lead duyệt 2026-12-26, chờ Q | ngắn: 67,1 s, `OK: 67 khung, không lỗi`, I=-14.0 LUFS, TP=-3.9 dBTP; dài: 565,6 s, `OK: 566 khung, không lỗi`, I=-14.0 LUFS, TP=-3.1 dBTP, có `.srt` |
| 010 what-is-ai-agent | xong, chờ Q xem | **xong**, 560.9 s, -14.0 LUFS, -4.0 dBTP, lead duyệt 2026-12-26, chờ Q | ngắn: 65,5 s, `OK: 66 khung, không lỗi`, I=-14.0 LUFS, TP=-3.9 dBTP; dài: 570,5 s, `OK: 571 khung, không lỗi`, I=-14.0 LUFS, TP=-3.3 dBTP, có `.srt` |
| 011 what-is-mcp | **xong**, 65.7 s, -14.0 LUFS, -4.6 dBTP, lead duyệt 2026-12-26, chờ Q | **xong**, 554.7 s, -14.0 LUFS, -4.1 dBTP, lead duyệt 2026-12-26, chờ Q | ngắn: 65,4 s, `OK: 65 khung, không lỗi`, I=-14.0 LUFS, TP=-4.4 dBTP; dài: 558,8 s, `OK: 559 khung, không lỗi`, I=-14.0 LUFS, TP=-3.3 dBTP, có `.srt` |
| 012 project-ai-study-buddy | xong, chờ Q xem | **xong**, 551.9 s, -14.0 LUFS, -4.1 dBTP, lead duyệt 2026-12-26, chờ Q | ngắn: 63,3 s, `OK: 63 khung, không lỗi`, I=-14.0 LUFS, TP=-3.6 dBTP; dài: 556,4 s, `OK: 556 khung, không lỗi`, I=-14.0 LUFS, TP=-1.8 dBTP, có `.srt` |

## Chạy tiếp 2026-12-24 (thứ tự theo bài)

Còn 11 video: dài 003–012 và ngắn 012. Lead đọc lại từng kịch bản trước khi giao,
rồi mới mở bài cho `sonnet-1`; bài chưa mở thì không dựng.

1. Dài 003, rồi dài 004, … tới dài 011.
2. Bài 012: bản ngắn trước, bản dài sau.
3. Bài nào đủ cả hai bản đã duyệt thì đổi `lesson.md` sang `recorded` (001 và 002 đã đổi).

| Bài | Lead soát lại kịch bản | Ghi chú |
|---|---|---|
| 003 dài | xong, mở | bỏ một `react` thừa, sửa hình cảnh 21, 23, 34 |
| 004 dài | xong, mở | sửa hình cảnh 42 cho khớp lời |
| 012 ngắn | xong, chờ tới lượt | thêm tiêu đề cảnh 9; bản raw cũ trượt `frame_check` ở 9–15 s và 28–32 s |
| 005 dài | xong | đổi chỗ cảnh "Mô tả ba thứ" ra sau câu chuyện "sốt cao"; sửa màu, từ neo |
| 006 dài | xong | gộp hai cảnh nói cùng một ý (người xem lại) |
| 007 dài | xong | thêm tiêu đề, bớt 2 `react`, sửa từ neo |
| 008 dài | xong | thêm tiêu đề, bớt 2 `react`, cảnh chat một bong bóng được bổ sung |
| 009 dài | xong | thêm tiêu đề, giãn lại các `react` |
| 010 dài | xong | tách "prompt injection" thành ví dụ rồi định nghĩa, sửa một từ neo sai chỗ |
| 011 dài | xong | thêm tiêu đề, sửa dấu đúng/sai ở cảnh từ chối quyền |
| 012 dài | xong | bỏ đoạn lặp ở chặng bốn, thêm tiêu đề |

Bài học cho cổng 1: cảnh chat chỉ có một bong bóng ngắn, hoặc cảnh versus 9:16 không
tiêu đề và ít chữ, sẽ trượt `frame_check`; sửa kịch bản trước khi build.
