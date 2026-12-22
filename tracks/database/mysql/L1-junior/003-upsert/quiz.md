# Quiz: Upsert trong MySQL

1. Vì sao không `SELECT` rồi mới `INSERT`?
2. `AS new` trong upsert đại diện cho gì? Cách viết cũ là gì?
3. MySQL phát hiện trùng dựa vào khóa nào? Khác PostgreSQL ở đâu?
4. Kể ba thứ có thể mất khi dùng `REPLACE`.
5. `INSERT IGNORE` bỏ qua những gì ngoài lỗi trùng khóa?
6. **Đoán kết quả.** `t(k PRIMARY KEY, n)` có `('a', 1)`. Upsert cộng dồn với `('a', 2)`, `('b', 3)`. Bảng còn gì?
7. **Tìm lỗi.** Sau khi đồng bộ, `id` của sản phẩm thay đổi mỗi đêm. Câu lệnh nào gây ra?
8. **Tìm lỗi.** `Duplicate entry 'a@x.vn' for key 'users.email'`. Ứng dụng nên báo gì cho người dùng?
9. `LEAST(a, b)` khác `MIN(a)` thế nào?
10. Upsert nào idempotent: cộng dồn, hay ghi đè bằng giá trị mới?

<details>
<summary>Đáp án gợi ý</summary>

1. Người khác có thể ghi vào giữa hai câu.
2. Dòng định ghi. `VALUES(cột)`, đã lỗi thời.
3. Mọi khóa chính và `UNIQUE`; PostgreSQL cho chọn khóa trong `ON CONFLICT (...)`.
4. Giá trị các cột không nhắc tới, `id` cũ, các dòng con (khi `CASCADE`).
5. Lỗi chuyển kiểu, giá trị ngoài khoảng, `NULL` vào cột cấm `NULL`.
6. `a 3`, `b 3`.
7. `REPLACE`.
8. "Email này đã được dùng", không hiện nguyên thông báo của cơ sở dữ liệu.
9. `LEAST` so các giá trị trong một dòng; `MIN` gộp nhiều dòng.
10. Ghi đè.

</details>
