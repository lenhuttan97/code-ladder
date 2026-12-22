# Quiz: GROUP BY và hàm tổng hợp

1. `COUNT(*)`, `COUNT(email)`, `COUNT(DISTINCT email)` khác nhau thế nào?
2. Xếp theo thứ tự xử lý: `HAVING`, `FROM`, `ORDER BY`, `GROUP BY`, `WHERE`, `SELECT`.
3. Vì sao `WHERE SUM(total) > 100` không hợp lệ? Viết lại cho đúng.
4. **Đoán kết quả.** Cột `score` có 10, `NULL`, 20:
   ```sql
   SELECT COUNT(*), COUNT(score), AVG(score), SUM(score) FROM t;
   ```
5. **Đoán kết quả.** Bảng trống: `SELECT COUNT(*), SUM(x) FROM empty_table;`
6. Viết truy vấn cho câu hỏi: "Doanh thu mỗi tháng, chỉ tính đơn đã thanh toán, chỉ hiện
   tháng trên 1 triệu", với `orders(month, status, total)`.
7. **Tìm lỗi.** PostgreSQL từ chối `SELECT city, name, COUNT(*) FROM users GROUP BY city;`.
   Vì sao?
8. **Tìm lỗi.** Khách chưa mua gì vẫn hiện `1` đơn sau `LEFT JOIN`. Sửa chỗ nào?
9. Điều kiện "đơn từ năm 2026" và "nhóm có trên 5 đơn" đặt ở mệnh đề nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Số dòng; số dòng có `email` khác `NULL`; số email khác nhau.
2. `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `SELECT`, `ORDER BY`.
3. `WHERE` chạy trước khi có nhóm. Dùng `GROUP BY ... HAVING SUM(total) > 100`.
4. `3`, `2`, `15.0`, `30`. Đáp án sai thường gặp: `AVG` là 10.
5. `0` và `NULL`.
6. ```sql
   SELECT month, SUM(total) AS revenue
   FROM orders
   WHERE status = 'paid'
   GROUP BY month
   HAVING SUM(total) > 1000000
   ORDER BY month;
   ```
7. Một thành phố có nhiều `name`, không biết lấy cái nào. Bỏ `name` hoặc thêm vào
   `GROUP BY`.
8. Đổi `COUNT(*)` thành `COUNT(orders.id)`.
9. `WHERE` (từng dòng) và `HAVING` (từng nhóm).

</details>
