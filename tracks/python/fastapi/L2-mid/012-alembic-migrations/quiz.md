# Quiz: Alembic

Trả lời mà không mở lại bài.

1. `revision` và `down_revision` để làm gì?
2. Alembic biết cơ sở dữ liệu đang ở bản nào bằng cách nào?
3. Viết ba bước thêm cột `country` bắt buộc vào bảng đã có 10 000 hàng.
4. Bản sinh tự động có `drop_column("price")` và `add_column("unit_price")`. Bạn làm gì?
5. Bản sinh tự động muốn xóa mọi bảng. Nguyên nhân?
6. `alembic check` trong CI phát hiện được lỗi gì?
7. Vì sao không `import` model của ứng dụng trong một migration sửa dữ liệu?
8. `Multiple head revisions are present`. Chuyện gì đã xảy ra?

<details><summary>Đáp án gợi ý</summary>

1. Mã của migration và mã của cái đứng trước, để xếp thành chuỗi.
2. Bảng `alembic_version`.
3. Thêm cột cho phép `NULL`; `UPDATE` điền giá trị; đặt `NOT NULL`.
4. Thay bằng lệnh đổi tên cột, nếu không sẽ mất dữ liệu.
5. `env.py` chưa nhập module chứa model, nên metadata trống.
6. Model đã đổi mà quên tạo migration.
7. Model sẽ thay đổi, còn migration phải chạy được mãi.
8. Hai migration cùng nối vào một cái trước. Dùng `alembic merge heads`.

</details>
