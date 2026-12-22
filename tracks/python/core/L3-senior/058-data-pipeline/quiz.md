# Quiz: Pipeline dữ liệu

Trả lời mà không mở lại bài.

1. Ba chữ E, T, L là gì? Bước nào quyết định một hàng có hợp lệ không?
2. Vì sao kiểm tra dữ liệu ở một cửa thay vì rải khắp nơi?
3. Idempotent nghĩa là gì? Cho một ví dụ có và một ví dụ không.
4. Viết phần cuối câu `INSERT` để hàng trùng `order_id` được cập nhật thay vì lỗi.
5. Hai cách xử lý hàng hỏng đều dở: dừng ngay, và im lặng bỏ qua. Dở ở đâu? Cách thứ ba là gì?
6. File hôm nay có 95% hàng hỏng. Vì sao không nên nạp 5% còn lại?
7. Vì sao log số dòng và lý do, không log cả hàng?
8. Vì sao phải ghi tất cả trong một giao dịch?
9. Ngày `03/04/2026` xuất hiện trong file. Bạn làm gì?

<details><summary>Đáp án gợi ý</summary>

1. Extract, transform, load. Transform.
2. Phía sau chỉ nhận dữ liệu đã đúng; luật nằm một chỗ, dễ sửa và test.
3. Chạy nhiều lần cho cùng kết quả. Có: ghi đè theo khóa. Không: `INSERT` thêm mỗi lần chạy.
4. `ON CONFLICT (order_id) DO UPDATE SET ... = excluded....`
5. Dừng ngay: một hàng xấu chặn cả ngày dữ liệu. Im lặng: mất dữ liệu mà không ai biết. Loại ra kèm lý do.
6. Nhiều khả năng cả file sai định dạng hoặc sai nguồn; nạp vào sẽ ra báo cáo sai.
7. Hàng có thể chứa dữ liệu cá nhân. Số dòng đủ để tìm lại.
8. Lỗi giữa chừng thì không để lại nửa file trong bảng.
9. Từ chối và hỏi bên gửi: không biết ngày hay tháng đứng trước.

</details>
