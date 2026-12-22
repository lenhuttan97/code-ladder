# Quiz: Cấu hình theo môi trường

Trả lời mà không mở lại bài.

1. Thứ nào là cấu hình, thứ nào là code: địa chỉ database, số chữ số sau dấu phẩy khi in tiền, khóa API, tên bảng?
2. `os.environ.get("PORT")` trả kiểu gì khi biến là `8000`? Khi biến không tồn tại?
3. Vì sao đọc hết cấu hình lúc khởi động tốt hơn đọc khi cần?
4. Tìm lỗi: `debug = bool(os.environ.get("DEBUG"))`.
5. Vì sao `DATABASE_URL` không nên có giá trị mặc định?
6. File `.env` có `PORT=8000`, máy chạy với `PORT=9000`. Dùng giá trị nào, vì sao?
7. Lỡ commit khóa API. Kể các bước theo đúng thứ tự.
8. Làm sao test hàm đọc cấu hình mà không sửa biến môi trường thật?

<details><summary>Đáp án gợi ý</summary>

1. Cấu hình: địa chỉ database, khóa API. Code: hai thứ còn lại, vì giống nhau ở mọi nơi.
2. Chuỗi `"8000"`; `None`.
3. Lỗi lộ ra lúc triển khai, không phải lúc khách đang dùng.
4. `"False"` và `"0"` cũng thành `True`. So với danh sách từ cho phép.
5. Quên đặt biến thì chương trình phải dừng, không được âm thầm nối nhầm database.
6. 9000. Biến thật thắng để người vận hành ghi đè được.
7. Thu hồi và tạo khóa mới trước, rồi mới dọn lịch sử và thêm `.gitignore`.
8. Cho hàm nhận một từ điển, mặc định là `os.environ`.

</details>
