# Quiz: psql và kiểu dữ liệu

1. `\d users` và `SELECT * FROM users;` khác nhau thế nào? Cái nào là SQL?
2. Vì sao cần `-v pgdata:...` khi chạy container?
3. Chọn kiểu: (a) giá 12.50 đô la; (b) thời điểm đăng nhập; (c) ngày sinh; (d) mô tả sản phẩm.
4. `timestamptz` lưu múi giờ của người nhập không? Vậy nó lưu gì?
5. Vì sao `text` kèm `CHECK` thường tiện hơn `varchar(n)`?
6. **Đoán kết quả.** Phiên đặt `UTC`, ghi `'2026-01-01 10:00'` vào cột `timestamptz`. Phiên khác đặt `Asia/Ho_Chi_Minh` đọc ra mấy giờ?
7. **Tìm lỗi.** `relation "users" does not exist` dù `\dt` hiện bảng `Users`.
8. **Tìm lỗi.** `cannot insert a non-DEFAULT value into column "id"`. Vì sao có quy tắc này?
9. Khi nào chọn `uuid` thay cho `identity`?
10. `SELECT 1 / 3;` cho gì? Viết lại để có phần thập phân.

<details>
<summary>Đáp án gợi ý</summary>

1. `\d` là lệnh của `psql`, cho xem cấu trúc; `SELECT` là SQL, cho xem dữ liệu.
2. Giữ dữ liệu khi container bị xóa.
3. (a) `numeric(12, 2)`; (b) `timestamptz`; (c) `date`; (d) `text`.
4. Không. Lưu thời điểm quy về UTC.
5. Tốc độ như nhau, mà đổi giới hạn sau này dễ hơn.
6. 17:00.
7. Bảng tạo bằng `"Users"` có nháy kép; phải viết `"Users"` mỗi lần, hoặc đổi tên thành chữ thường.
8. Tránh giá trị tự ghi trùng với số tự sinh sau này.
9. Khi mã được sinh ở nhiều nơi, hoặc không muốn lộ số thứ tự ra ngoài.
10. `0`. `SELECT 1 / 3.0;` hoặc `1::numeric / 3`.

</details>
