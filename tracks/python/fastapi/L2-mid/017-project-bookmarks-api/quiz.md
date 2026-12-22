# Quiz: API bookmark

Trả lời mà không mở lại bài.

1. Vì sao đặt `require_token` ở router thay vì ở từng endpoint?
2. So token bằng `==` có vấn đề gì?
3. Endpoint `/check` là `async def` nhưng cần đọc cơ sở dữ liệu bằng SQLAlchemy đồng bộ. Xử lý thế nào?
4. Test nào sẽ báo nếu ai đó bỏ `selectinload`?
5. SSRF là gì? Cho một địa chỉ nguy hiểm.
6. Nhãn `web` đã có, lưu bookmark mới cũng có nhãn `web`. Code phải làm gì để không lỗi?
7. Vì sao test không gọi internet thật? Code làm thế nào để thay được?
8. Token chỉ có 5 ký tự. Chương trình phản ứng lúc nào, và vì sao như vậy là tốt?

<details><summary>Đáp án gợi ý</summary>

1. Route mới tự được bảo vệ, không thể quên.
2. Thời gian so sánh lộ thông tin về số ký tự đầu đúng.
3. `await asyncio.to_thread(service.list, ...)`.
4. Test đếm số câu truy vấn.
5. Máy chủ bị lừa gọi tới mạng nội bộ. `http://169.254.169.254/`, `http://localhost:...`.
6. Tìm nhãn đã có rồi dùng lại, chỉ tạo nhãn còn thiếu.
7. Chậm và không ổn định. Hàm gọi mạng là một dependency nên override được.
8. Lúc khởi động, vì `min_length=16`. Sai cấu hình lộ ra trước khi có khách.

</details>
