# Quiz: SQLAlchemy ORM

Trả lời mà không mở lại bài.

1. Engine, model và session, mỗi thứ sống bao lâu trong một ứng dụng web?
2. Viết `Mapped` cho cột `phone` cho phép trống, và cột `age` bắt buộc.
3. `flush` và `commit` khác nhau thế nào?
4. Viết câu lệnh lấy 5 cuốn sách đắt nhất.
5. Trang danh sách 50 đơn hàng chạy 51 câu SQL. Chuyện gì đang xảy ra? Sửa ra sao?
6. `DetachedInstanceError` nghĩa là gì?
7. Sau khi bắt `IntegrityError`, câu truy vấn kế tiếp lại lỗi. Thiếu gì?
8. Vì sao `where(not Book.author_id)` sai?

<details><summary>Đáp án gợi ý</summary>

1. Engine: suốt đời ứng dụng. Model: là định nghĩa. Session: một request.
2. `phone: Mapped[str | None]`, `age: Mapped[int]`.
3. `flush` gửi SQL nhưng còn hủy được; `commit` chốt.
4. `session.scalars(select(Book).order_by(Book.price.desc()).limit(5)).all()`.
5. N+1: mỗi đơn thêm một câu lấy dữ liệu liên quan. `selectinload`.
6. Đọc dữ liệu chưa nạp của một đối tượng đã rời session.
7. `session.rollback()`.
8. `not` được Python tính ngay, không thành SQL. Dùng `~` hoặc `is_(None)`.

</details>
