# Quiz: UPDATE và DELETE

1. Viết lại ba bước an toàn trước khi chạy một lệnh `DELETE`.
2. `DELETE FROM orders;` làm gì? Cơ sở dữ liệu có hỏi lại không?
3. Vì sao nên lọc theo `id` khi sửa một dòng cụ thể?
4. Viết câu tăng `stock` thêm 5 cho sản phẩm `id` 7 mà không cần đọc giá trị cũ trước.
5. Muốn bỏ trống cột `note` của một dòng nhưng giữ dòng đó. Dùng lệnh nào?
6. **Đoán kết quả.** Bảng `t` có cột `n` với các giá trị 1, 2, 3:
   ```sql
   BEGIN;
   DELETE FROM t WHERE n > 1;
   ROLLBACK;
   SELECT COUNT(*) FROM t;
   ```
7. Câu 6 mà thay `ROLLBACK` bằng `COMMIT` thì ra mấy? Còn lấy lại được không?
8. **Tìm lỗi.** `UPDATE users SET name = 'Lan' AND age = 20 WHERE id = 1;`
9. **Tìm lỗi.** Lệnh này chạy không báo gì mà không xóa dòng nào, dù có dòng trống email:
   `DELETE FROM users WHERE email = NULL;`

<details>
<summary>Đáp án gợi ý</summary>

1. `SELECT` với đúng `WHERE` đó để xem dòng; đổi thành `DELETE` giữ nguyên `WHERE`; kiểm
   tra số dòng. Dữ liệu quan trọng thì `BEGIN` trước.
2. Xóa mọi dòng, bảng vẫn còn. Không hỏi lại.
3. `id` là duy nhất; tên hay ngày có thể trùng nên sửa lây dòng khác.
4. `UPDATE products SET stock = stock + 5 WHERE id = 7;`
5. `UPDATE ... SET note = NULL WHERE id = ...`. `DELETE` xóa cả dòng.
6. `3`.
7. `1`. Không lấy lại được bằng `ROLLBACK` nữa, chỉ còn bản sao lưu.
8. Các cột trong `SET` cách nhau bởi dấu phẩy: `SET name = 'Lan', age = 20`. Trong SQLite
   câu sai vẫn chạy và ghi giá trị lạ vào `name`.
9. So với `NULL` bằng `=` không bao giờ đúng. Dùng `email IS NULL`.

</details>
