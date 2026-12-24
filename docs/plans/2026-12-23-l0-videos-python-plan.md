# Plan: video L0 python/core

Spec: `docs/specs/2026-12-23-l0-videos-python.md`. Làm trên `master` như plan LLM. Q cho viết
kịch bản từ 2026-12-24, trước khi plan LLM xong; dựng video vẫn đợi LLM và theme mới.

## Việc chuẩn bị

- [x] Theme Python: tông A "xanh đêm" (Q chọn lại 2026-12-24, thay tông B), chữ rõ hơn mẫu đầu. Mẫu L0: `video-engine/out/demo/theme-python/final-L0.png`. Mọi cấp độ, FastAPI và Django dùng chung màu này.
- [x] Kiểm lại phiên bản Python ở python.org, sửa bài 001 nếu đã cũ. Ngày 2026-12-24: 3.15.3 (8/12/2026), khớp bài, không sửa.
- [ ] Vẽ minh hoạ còn thiếu trong bảng "Hình đời thường", thêm vào kho.

## Mỗi bài, lần lượt video ngắn rồi video dài

1. `video-script` Step 1–4: `PLAN-<fmt>.md`, lời đọc.
2. `video-storyboard` Step 5–11: `STORYBOARD-<fmt>.md`, `check_storyboard` 0 lỗi.
3. `video-build` Step 12–22: giọng, mốc từ, dựng, kiểm, render, master.
4. Cập nhật bảng dưới kèm số đo; `lesson.md` → `recorded` khi xong cả hai.

## Viết kịch bản (`sonnet-2` viết, lead duyệt)

Mỗi bài ra bốn file trong `video-engine/productions/python/core/<slug>/`: `PLAN-` và
`STORYBOARD-` cho `tiktok` và `youtube` (Step 1–10). Chưa thu giọng, chưa dựng.

Thứ tự: bài 001 (hai bản) trước, gửi lead duyệt rồi mới viết tiếp 002, 003, …

Đạt khi:

1. `fill_storyboard` rồi `check_storyboard`: 0 `[LỖI]`, 0 cảnh báo.
2. Bản dài ước 540–900 s, bản ngắn 60–180 s. Không lặp ý để cho đủ giờ.
3. Loại `beginner`: không có cảnh `code`, `terminal`, `mistake`; mỗi cảnh tối đa một dòng code.
   Ngoại lệ: cảnh chat diễn lại REPL hoặc một lỗi được ghi cả lệnh lẫn thông báo của máy.
4. Mọi con số, tên, lỗi có trong `lesson.md` hoặc `quiz.md`. Số phiên bản Python: đối chiếu
   python.org và ghi URL vào Notes của plan; lệch với bài thì báo lead, không tự sửa bài.
5. Đủ khối, cú lật và hình đời thường của bài đó trong bảng "Từng bài" của spec.
6. Mục sáng lên đúng lúc lời đọc nói tới nó, theo đúng thứ tự; mục đầu sáng trong 6 s đầu.
7. Không có hai `react` liền nhau; `react` đáp đúng ý cảnh ngay trước, lời dài ít nhất 6 chữ
   (câu quá ngắn giọng hay đọc hỏng), dưới 3 s.
8. Cảnh `board` nào cũng có tiêu đề; cảnh chat có ít nhất hai bong bóng; tiêu đề nêu số
   lượng thì khớp số mục.
9. Màu cố định cả playlist: biến là nhãn vàng (`c` 6), giá trị là món đồ xanh (`c` 1), lỗi
   `err`, đúng `ok`.
10. Bản ngắn không nhắc YouTube; lời gọi là "đầy đủ ở mô tả và bình luận". Không dùng "ví von".
11. Ký hiệu và tên trong code viết ra cách đọc trong `voiceover`; liệt kê các cách đọc đã chọn
    trong Notes của plan.
12. Bản ngắn và bản dài không chép nguyên câu của nhau, trừ tên thuật ngữ.

## Tiến độ

| Bài | Ngắn | Dài | Bằng chứng |
|---|---|---|---|
| 000 what-is-python | kịch bản đạt (lead duyệt 2026-12-25), chưa dựng, ước 64 s | kịch bản đạt (lead duyệt 2026-12-25), chưa dựng, ước 517 s | `check_storyboard` thoát 0, không in dòng nào |
| 001 install-and-run | kịch bản đạt (lead duyệt 2026-12-25), chưa dựng, ước 67 s | kịch bản đạt (lead duyệt 2026-12-25), chưa dựng, ước 499 s | `check_storyboard` thoát 0, không in dòng nào |
| 002 hello-world | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 63 s | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 584 s | 1 cảnh báo `new_asset_pending` (hình hộp dán nhãn, chờ lead vẽ) |
| 003 data-types | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 61 s | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 546 s | `check_storyboard` thoát 0, không in dòng nào |
| 004 operators | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 63 s | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 552 s | `check_storyboard` thoát 0, không in dòng nào |
| 005 strings | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 63 s | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 577 s | `check_storyboard` thoát 0, không in dòng nào |
| 006 input-and-cast | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 60 s | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 522 s | `check_storyboard` thoát 0, không in dòng nào |
| 007 conditionals | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 60 s | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 526 s | `check_storyboard` thoát 0, không in dòng nào |
| 008 match-case | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 60 s | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 520 s | `check_storyboard` thoát 0, không in dòng nào |
| 009 loops | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 61 s | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 532 s | `check_storyboard` thoát 0, không in dòng nào |
| 010 lists | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 63 s | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 534 s | `check_storyboard` thoát 0, không in dòng nào |
| 011 project-number-guess | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 66 s | kịch bản đạt (lead duyệt 2026-12-24), chưa dựng, ước 538 s | `check_storyboard` thoát 0, không in dòng nào |
