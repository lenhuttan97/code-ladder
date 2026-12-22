# Quiz: Index

Trả lời mà không mở lại bài.

1. Giải thích cho một người chưa biết lập trình vì sao index giúp tìm nhanh hơn.
2. `SCAN` và `SEARCH` trong `EXPLAIN QUERY PLAN` khác nhau thế nào?
3. Bảng `users` có `id INTEGER PRIMARY KEY` và `email TEXT UNIQUE`. Có cần chạy
   `CREATE INDEX` cho hai cột này không? Vì sao?
4. Có index `(city, age)`. Với mỗi điều kiện, index có giúp tra thẳng không?
   a) `city = 'Huế'` b) `age = 20` c) `city = 'Huế' AND age > 20`
5. Truy vấn `WHERE user_id = ? ORDER BY created_at DESC LIMIT 10` chạy chậm. Viết một index
   phục vụ cả lọc lẫn sắp xếp.
6. Cột `email` có index nhưng truy vấn này vẫn quét hết bảng. Vì sao?

   ```sql
   SELECT * FROM users WHERE lower(email) = 'lan@example.com';
   ```

7. Viết lại điều kiện `strftime('%Y', created_on) = '2026'` để dùng được index trên
   `created_on`.
8. Một bạn tạo index cho cả 12 cột của bảng log, bảng này nhận hàng nghìn lượt ghi mỗi giây
   và hiếm khi được đọc. Nêu hai hậu quả.
9. Bảng `order_items` có khóa ngoại `product_id`. Trong PostgreSQL, tìm mọi dòng của một sản
   phẩm có được index hỗ trợ sẵn không? Trong MySQL (InnoDB) thì sao?

<details><summary>Đáp án gợi ý</summary>

1. Dữ liệu trong index đã sắp thứ tự nên có thể nhảy tới gần chỗ cần tìm, như tra mục lục,
   thay vì đọc từng trang.
2. `SCAN` đọc toàn bộ bảng hoặc index. `SEARCH` chỉ đọc phần khớp điều kiện.
3. Không. Khóa chính và `UNIQUE` đã có sẵn đường tra nhanh. Tạo thêm chỉ tốn chỗ và làm chậm
   ghi.
4. a) Có. b) Không, `age` không đứng đầu. c) Có, dùng được cả hai cột.
5. `CREATE INDEX idx_posts_user_created ON posts (user_id, created_at);` Index đọc được cả hai
   chiều nên không bắt buộc ghi `DESC`. Sai hay gặp: đảo thành `(created_at, user_id)`.
6. Index sắp theo `email`, không theo `lower(email)`. Sửa: lưu email dạng chữ thường và so
   trực tiếp, hoặc tạo index trên biểu thức `lower(email)`.
7. `created_on >= '2026-01-01' AND created_on < '2027-01-01'`.
8. Mỗi lần ghi phải sửa thêm 12 index nên ghi chậm; dữ liệu chiếm nhiều đĩa hơn hẳn.
9. PostgreSQL: không, phải tự tạo. MySQL InnoDB: có, index được tạo cùng khóa ngoại.

</details>
