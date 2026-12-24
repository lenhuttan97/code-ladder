# Kịch bản video L1 cho python/core (bài 012–029)

Ngày: 2026-12-24. Nối tiếp [spec L0](2026-12-23-l0-videos-python.md); theme và nhận diện giữ nguyên.

## Mục tiêu

Mỗi bài L1 (`tracks/python/core/L1-junior/012…029`, đều `verified`) có kịch bản một video ngắn và
một video dài, loại `tech`, dùng chung theme Python của L0. Chỉ viết `PLAN-` và `STORYBOARD-`; chưa thu giọng, chưa dựng.

## Yêu cầu

1. Video dài ước 480–900 s (mục tiêu 10–15 phút khi đủ nội dung), video ngắn 60–180 s. Cảnh đạt
   sàn thời lượng của `scene-catalog.json`. Câu nào bỏ đi mà không mất ý thì bỏ.
2. Video `tech` trả lời "làm thế nào, và vì sao làm vậy" (`docs/video-style.md`).
3. Code trên màn hình lấy từ `code/` của bài, kèm kết quả chạy thật (`code.output` hoặc `terminal`).
4. Thẻ `mistake` chứa tối đa 7 dòng, 39 ký tự mỗi dòng. Khi `code/` không có bản sửa vừa thẻ,
   đặt đoạn rút gọn ở `video-engine/productions/python/core/<slug>/snippets/`, mỗi file kèm
   `.expected` và phải chạy ra đúng nội dung đó. Không sửa file trong `tracks/`.
   Snippet import module của bài thì không chép module đó; chạy từ `snippets/` bằng
   `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<thư mục code/ của bài> python3 <file>.py`.
5. Video ngắn giải một vấn đề, tối đa 2 cảnh code (file ≤ 8 dòng), không `terminal`,
   không nhắc YouTube; lời gọi là "đầy đủ ở mô tả và bình luận".
6. Video dài có: hỏi trước khi giải thích (ít nhất 3 lượt), `react` cách nhau dưới 120 s,
   một cảnh so sánh, các lỗi của mục "Lỗi hay gặp", một cảnh tự làm, `summary` rồi `cta`.
7. Cảnh hỏi không tô màu hay icon đúng/sai; cảnh trước không lộ đáp án.
8. Cảnh so sánh Java/Python/Node.js chỉ làm khi bài có code của cả ba; không tự viết thêm.
9. Output của cảnh code ở video dài chỉ giữ dòng đang nói tới, mỗi dòng tối đa 20 ký tự nếu cắt
   được mà vẫn đúng như máy in; không chép lại dòng cũ, không hiện đáp án của câu hỏi phía sau.

## Thứ tự và kiểm duyệt

Bài 012 làm mẫu trước, lead duyệt, rồi mới viết 013–029, mỗi đợt tối đa 3 bài.
