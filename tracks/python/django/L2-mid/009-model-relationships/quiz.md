# Quiz: Quan hệ giữa model

Trả lời mà không mở lại bài.

1. Khóa học có nhiều học viên, học viên học nhiều khóa, cần lưu ngày ghi danh. Khai báo thế nào?
2. `related_name` để làm gì? Khi nào bắt buộc?
3. Chọn `on_delete` cho `OrderItem.order` và `OrderItem.product`. Giải thích.
4. `SET_NULL` cần thêm điều kiện gì ở trường?
5. `select_related("tags")` với `tags` là n-n báo lỗi. Dùng gì thay thế?
6. Đã `prefetch_related("tags")` mà vẫn thấy N+1. Nghi ngờ dòng code nào?
7. Bảo đảm mỗi cuốn sách chỉ có một lượt mượn đang mở, kể cả khi hai người bấm cùng lúc. Đặt quy tắc ở đâu?
8. `user.profile` ném lỗi với vài người dùng. Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. `ManyToManyField(..., through="Enrollment")`, với model `Enrollment` có hai khóa ngoại và ngày.
2. Đặt tên cho đường đi ngược. Bắt buộc khi hai trường cùng trỏ tới một model.
3. `order`: `CASCADE`, vì dòng hàng vô nghĩa khi không có đơn. `product`: `PROTECT`, để không mất lịch sử bán hàng.
4. `null=True`.
5. `prefetch_related`.
6. `.filter(...)` hoặc `.order_by(...)` trên quan hệ đã lấy trước.
7. `UniqueConstraint` có điều kiện trong cơ sở dữ liệu.
8. Họ chưa có hồ sơ; quan hệ 1-1 không tự tạo bản ghi.

</details>
