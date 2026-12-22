# Quiz: SQL từ code

Trả lời mà không mở lại bài.

1. Giải thích vì sao tham số ràng buộc chặn được SQL injection. Nói về **thời điểm** câu SQL được phân
   tích.
2. Người dùng nhập `x' OR 'a'='a` vào ô email. Viết ra câu SQL thật sự chạy nếu code là
   `f"SELECT * FROM users WHERE email = '{email}'"`. Câu đó trả về những ai?
3. Sửa dòng sau:

   ```python
   conn.execute("DELETE FROM notes WHERE id = " + note_id)
   ```

4. Lệnh sau báo `Incorrect number of bindings supplied`. Tìm lỗi:

   ```python
   conn.execute("SELECT * FROM users WHERE name = ?", ("Minh"))
   ```

5. Vì sao `ORDER BY ?` không báo lỗi nhưng cũng không sắp xếp? Làm thế nào cho đúng?
6. Viết phần SQL và tham số để tìm các đơn có `status` nằm trong một danh sách Python `statuses`.
7. `with conn:` làm gì khi khối lệnh ném lỗi? Nó có đóng kết nối không?
8. Đồng nghiệp nói: "Trường này là số nên ghép chuỗi cũng không sao." Đưa một đầu vào làm câu này sai.
9. Tìm kiếm bằng `LIKE` với tham số: dấu `%` đặt ở câu SQL hay ở giá trị?

<details><summary>Đáp án gợi ý</summary>

1. Câu SQL được phân tích khi chỉ có dấu giữ chỗ, nên cấu trúc lệnh đã cố định. Giá trị gửi sau chỉ
   được dùng làm dữ liệu.
2. `SELECT * FROM users WHERE email = 'x' OR 'a'='a'`. Trả về mọi người dùng.
3. `conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))`.
4. Thiếu dấu phẩy: `("Minh")` là chuỗi 4 ký tự. Viết `("Minh",)`.
5. Tham số là giá trị, nên mọi hàng có cùng khóa sắp xếp. Chọn tên cột từ allowlist rồi mới ghép.
6. `placeholders = ", ".join("?" for _ in statuses)`, câu `... WHERE status IN ({placeholders})`, tham
   số `list(statuses)`. Danh sách rỗng thì trả về rỗng, không chạy SQL.
7. `ROLLBACK` rồi ném lỗi tiếp. Không đóng kết nối.
8. `1 OR 1=1`: giá trị đến từ người dùng là chuỗi, không ai bảo đảm nó là số.
9. Ở giá trị: `(f"%{keyword}%",)`.

</details>
