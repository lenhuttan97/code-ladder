# Quiz: View

Trả lời mà không mở lại bài.

1. View lưu gì trong cơ sở dữ liệu, và không lưu gì?
2. Bạn tạo view rồi thêm 100 hàng vào bảng gốc. View có thấy chúng không? Vì sao?
3. Viết view `active_users` gồm `id` và `name` của người dùng có `status = 'active'`, trong bảng
   `users (id, name, email, status)`.
4. Truy vấn trên view đang chậm. Một bạn đề nghị "tạo index cho view" trong SQLite. Nên làm gì
   thay vào đó?
5. View thường và materialized view khác nhau ở hai điểm nào?
6. Đoán kết quả:

   ```sql
   CREATE TABLE t (n INTEGER);
   INSERT INTO t VALUES (1), (2), (3);
   CREATE VIEW big AS SELECT n FROM t WHERE n > 1;
   DELETE FROM t WHERE n = 3;
   SELECT COUNT(*) FROM big;
   ```

7. Vì sao cơ sở dữ liệu không thể nhận lệnh `UPDATE order_totals SET total = 0`, với `total` là
   kết quả của `SUM`?
8. Công thức tính tổng đơn bị chép ở năm màn hình. Nêu lợi ích của việc đưa nó vào view khi cần
   thêm phí vận chuyển.
9. Bạn dùng view để che lương nhân viên nhưng vẫn cho đồng nghiệp quyền đọc bảng `employees`. Việc
   che có tác dụng không?

<details><summary>Đáp án gợi ý</summary>

1. Lưu câu `SELECT`. Không lưu các hàng kết quả.
2. Có, nếu chúng thỏa điều kiện của view: mỗi lần đọc, câu `SELECT` chạy lại trên bảng gốc.
3. `CREATE VIEW active_users AS SELECT id, name FROM users WHERE status = 'active';`
4. Tạo index trên bảng gốc, cho các cột mà truy vấn lọc hoặc nối. View không có dữ liệu để đánh
   index.
5. Materialized view lưu kết quả ra đĩa nên đọc nhanh, và phải làm mới nên có thể cũ.
6. `1` (chỉ còn hàng `n = 2`).
7. Một giá trị `total` đến từ nhiều hàng, nên không biết phải sửa hàng nào và sửa ra sao.
8. Sửa một chỗ và mọi màn hình cùng đúng, không sót chỗ nào.
9. Không. Họ đọc thẳng bảng gốc. Phải thu quyền trên bảng và chỉ cấp quyền trên view.

</details>
