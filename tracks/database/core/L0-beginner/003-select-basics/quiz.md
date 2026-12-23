# Quiz: Truy vấn SELECT

1. Viết truy vấn lấy mọi cột của bảng `movies`, rồi truy vấn chỉ lấy `name` và `minutes`.
2. Trong chương trình thật, vì sao nên ghi tên cột thay cho `*`?
3. Bảng `orders` có 100 đơn của 12 khách. `SELECT customer FROM orders` trả về
   mấy hàng? Thêm `DISTINCT` thì mấy hàng?
4. Bảng `rectangles` có `width` và `length`. Viết truy vấn tính diện tích, đặt tên cột là
   `area`.
5. Chạy `SELECT price * 2 FROM products;` xong, giá trong bảng có tăng gấp đôi không?
6. **Đoán output.**
   ```sql
   CREATE TABLE tickets (id INTEGER, category TEXT, price INTEGER);
   INSERT INTO tickets VALUES (1, 'thường', 50000);
   INSERT INTO tickets VALUES (2, 'VIP', 90000);
   INSERT INTO tickets VALUES (3, 'thường', 50000);
   SELECT DISTINCT category FROM tickets;
   SELECT id, price + 5000 AS new_price FROM tickets;
   ```
7. **Tìm lỗi.** Bạn muốn lấy họ tên và email nhưng kết quả chỉ có một cột:
   `SELECT full_name email FROM customers;`. Sai ở đâu? Vì sao không báo lỗi?
8. **Tìm lỗi.** `SELECT name, price FORM products;` báo `near "products": syntax error`.
   Chữ nào gõ sai?
9. SQLite báo `no such column: tuoii`. Bạn kiểm tra gì trước?
10. **Trắc nghiệm.** `SELECT price, name FROM products;` trả về cột theo thứ tự nào?
    A. `name` rồi `price`, như trong bảng.
    B. `price` rồi `name`, như trong câu lệnh.
    C. Theo bảng chữ cái.

<details>
<summary>Đáp án gợi ý</summary>

1. `SELECT * FROM movies;` và `SELECT name, minutes FROM movies;`.
2. Không phải chuyển dữ liệu thừa, và người đọc biết truy vấn cần cột nào.
3. 100 hàng; 12 hàng.
4. `SELECT width * length AS area FROM rectangles;`.
5. Không. `SELECT` chỉ đọc. Đáp án sai thường gặp: có.
6. `thường`, `VIP`; rồi `1 | 55000`, `2 | 95000`, `3 | 55000`.
7. Thiếu dấu phẩy. SQL hiểu là lấy `full_name` và đặt tên cột là `email`. Sửa:
   `SELECT full_name, email FROM customers;`.
8. `FORM` phải là `FROM`. SQLite chỉ vào chữ ngay sau chỗ sai, vì `price FORM` vẫn hiểu
   được là đặt tên cột.
9. So tên cột với lệnh `CREATE TABLE`; ở đây thừa chữ `i`.
10. B.

</details>
