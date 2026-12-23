# Quiz: Sắp xếp và giới hạn

Các câu dùng bảng `books` 8 cuốn của bài.

1. Viết truy vấn lấy `title` và `published_year`, sách mới nhất đứng đầu.
2. Vì sao `SELECT * FROM books LIMIT 3;` không trả lời được câu "3 cuốn rẻ nhất"?
3. `ORDER BY category, price DESC` xếp như thế nào? `DESC` áp cho cột nào?
4. Mỗi trang 10 sản phẩm. Viết phần `LIMIT ... OFFSET ...` cho trang 4.
5. Sắp xếp các phần sau theo đúng thứ tự viết: `LIMIT`, `WHERE`, `FROM`, `ORDER BY`,
   `SELECT`.
6. **Đoán output.** Truy vấn này trả về mã nào, theo thứ tự nào?
   ```sql
   SELECT id FROM books WHERE category = 'Khoa học' ORDER BY price DESC;
   ```
7. **Tìm lỗi.** Bạn tìm cuốn cũ nhất bằng `ORDER BY published_year LIMIT 1` và nhận
   được cuốn chưa rõ năm. Vì sao? Sửa thế nào?
8. **Tìm lỗi.** `SELECT * FROM books ORDER BY price WHERE category = 'Tin học';` báo lỗi cú
   pháp. Sửa thế nào?
9. **Trắc nghiệm.** Bảng có 8 hàng. `ORDER BY price LIMIT 5 OFFSET 6` trả về mấy hàng?
   A. 5.
   B. 2.
   C. Báo lỗi vì không đủ hàng.
10. `LIMIT 3 OFFSET 2` lấy những hàng thứ mấy trong kết quả đã sắp xếp?

<details>
<summary>Đáp án gợi ý</summary>

1. `SELECT title, published_year FROM books ORDER BY published_year DESC;`.
2. Không có `ORDER BY` nên đó chỉ là 3 hàng nào đó. Cần `ORDER BY price LIMIT 3`.
3. Xếp theo loại tăng dần; trong cùng loại, giá giảm dần. `DESC` chỉ áp cho `price`.
   Đáp án sai thường gặp: áp cho cả hai cột.
4. `LIMIT 10 OFFSET 30`. Đáp án sai thường gặp: `OFFSET 40`.
5. `SELECT`, `FROM`, `WHERE`, `ORDER BY`, `LIMIT`.
6. 5 rồi 8 (110000, 50000).
7. SQLite xếp `NULL` đầu khi tăng dần. Thêm `WHERE published_year IS NOT NULL`, hoặc
   dùng `NULLS LAST`.
8. `WHERE` phải đứng trước `ORDER BY`:
   `SELECT * FROM books WHERE category = 'Tin học' ORDER BY price;`.
9. B. Bỏ qua 6, còn 2. `LIMIT` là số hàng nhiều nhất, thiếu thì trả ít hơn.
10. Hàng thứ 3, 4, 5.

</details>
