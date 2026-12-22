# Quiz: SQLite từ Python

Trả lời mà không mở lại bài.

1. `with conn:` và `with closing(conn):` khác nhau thế nào?
2. Chương trình thêm 100 hàng, không báo lỗi, nhưng lần chạy sau bảng trống. Nguyên nhân?
3. `conn.execute("SELECT name FROM users WHERE id = ?", (5,)).fetchone()[0]` có thể lỗi khi nào? Sửa ra sao?
4. Vì sao `import_all` đặt `executemany` trong `with conn:`?
5. Repository nhận kết nối qua constructor thay vì tự mở. Nêu hai lợi ích.
6. Vì sao đổi `sqlite3.IntegrityError` thành `DuplicateTitle`? Vì sao không đổi **mọi** `IntegrityError`?
7. Test tạo bảng bằng một kết nối `:memory:` rồi đọc bằng kết nối `:memory:` khác. Kết quả?
8. `update_price(99, ...)` cho id không tồn tại. SQLite có báo lỗi không? Làm sao biết?

<details><summary>Đáp án gợi ý</summary>

1. Cái đầu chốt hoặc hủy giao dịch và để kết nối mở; cái sau chỉ đóng.
2. Quên chốt: đóng kết nối làm mất thay đổi chưa chốt.
3. Khi không có hàng nào: `None[0]` báo `TypeError`. Lưu kết quả, kiểm tra `is None`.
4. Một hàng lỗi thì hủy cả nhóm, không để lại dữ liệu nửa vời.
5. Test dùng được `:memory:`; nhiều repository dùng chung được một kết nối và một giao dịch.
6. Nơi gọi không phải biết về SQLite. Các vi phạm khác (`CHECK`, `NOT NULL`) có nguyên nhân khác, đổi hết là báo sai.
7. `no such table`: mỗi kết nối có cơ sở dữ liệu riêng.
8. Không lỗi. Xem `cursor.rowcount`.

</details>
