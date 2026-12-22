# Quiz: API ghi chú

Trả lời mà không mở lại bài.

1. Vì sao `service.py` không được nhập `HTTPException`?
2. `exclude_unset` khác `exclude_none` ở điểm nào? Vì sao `PATCH` cần cái đầu?
3. Phân trang sắp theo `created_at` nhưng nhiều hàng có cùng thời điểm. Lỗi gì xảy ra? Sửa thế nào?
4. Client gửi `limit=1000000`. API này trả lời gì?
5. Ghi chú không tồn tại: ba endpoint đều trả 404 cùng một dạng. Code viết ở đâu?
6. Người dùng tìm `%` và nhận về mọi ghi chú. Thiếu gì?
7. Lợi ích của việc test chạy `alembic upgrade head` thay vì `create_all`?
8. Khi nào phân trang bằng con trỏ tốt hơn `offset`?

<details><summary>Đáp án gợi ý</summary>

1. Để dùng được ngoài HTTP, và để một chỗ quyết định mã trạng thái.
2. `exclude_unset` bỏ trường không được gửi; `exclude_none` bỏ trường có giá trị `None`, nên không xóa được giá trị một cách cố ý.
3. Hàng có thể lặp hoặc sót giữa các trang. Thêm `id` vào cuối `order_by`.
4. 422, vì `le=100`.
5. Một exception handler cho `NoteNotFound`.
6. `autoescape=True`.
7. Kiểm tra luôn migration, đúng thứ mà máy chủ sẽ chạy.
8. Dữ liệu lớn, hoặc dữ liệu mới chen vào liên tục.

</details>
