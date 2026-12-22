# Quiz: FastAPI với database

Trả lời mà không mở lại bài.

1. Engine và session được tạo ở đâu, và khi nào bị đóng?
2. Vì sao dùng `create_app(url)` thay vì một biến `app` toàn cục có địa chỉ cố định?
3. "Kiểm tra tên đã có chưa bằng `SELECT`, chưa có thì `INSERT`". Nêu tình huống làm nó hỏng.
4. Chọn mã: trùng tên; không có sản phẩm; `stock` là chữ; hết hàng.
5. `from_attributes=True` để làm gì?
6. Test báo `'State' object has no attribute 'engine'`. Bạn quên gì?
7. Lấy `product` từ session, đổi `product.name`. Có cần `session.add` không?
8. Vì sao `create_all` không đủ khi bảng cần thêm cột?

<details><summary>Đáp án gợi ý</summary>

1. Engine trong `lifespan`, đóng khi ứng dụng tắt. Session trong dependency, đóng sau mỗi request.
2. Test và máy thật dùng cơ sở dữ liệu khác nhau mà không sửa code.
3. Hai request cùng `SELECT` trước khi ai kịp `INSERT`.
4. 409; 404; 422; 409.
5. Cho Pydantic đọc thuộc tính của đối tượng ORM thay vì chỉ nhận `dict`.
6. Dùng `TestClient` trong `with` để `lifespan` chạy.
7. Không, nó đang được session theo dõi.
8. Nó chỉ tạo bảng còn thiếu, không sửa bảng đã có.

</details>
