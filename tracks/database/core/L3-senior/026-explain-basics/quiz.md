# Quiz: Đọc kế hoạch truy vấn

Trả lời mà không mở lại bài.

1. Kế hoạch truy vấn cho biết điều gì mà kết quả của truy vấn không cho biết?
2. Đọc kế hoạch sau và kể lại bằng lời cơ sở dữ liệu làm gì, bảng nào trước:

   ```
   SEARCH c USING INDEX idx_customers_city (city=?)
   SCAN o
   ```

3. Trong kế hoạch ở câu 2, có 20 khách khớp và 20 000 đơn. Khoảng bao nhiêu hàng của `o` bị xem? Sửa thế nào?
4. Khi nào `USE TEMP B-TREE FOR ORDER BY` đáng lo, khi nào bỏ qua được?
5. Một đồng nghiệp nói: "Có `SCAN orders USING COVERING INDEX`, vậy là dùng index rồi, nhanh." Sai ở đâu?
6. Cùng truy vấn, cùng dữ liệu, sau khi chạy `ANALYZE` thì kế hoạch đổi. Vì sao?
7. Viết index để truy vấn sau không `SCAN` và không cần sắp xếp riêng:
   `SELECT id FROM tasks WHERE owner_id = 5 ORDER BY due_on LIMIT 20`
8. `phone` là cột `TEXT` có index. Vì sao `WHERE CAST(phone AS INTEGER) = 901234567` không tra được index?
9. Trên máy của bạn, bảng có 8 hàng và kế hoạch là `SCAN`. Có cần thêm index không? Bạn cần làm gì để biết?

<details><summary>Đáp án gợi ý</summary>

1. Cách lấy dữ liệu: đọc bảng nào trước, tra index hay đọc hết, có phải sắp xếp riêng không.
2. Vòng ngoài tra index để lấy khách theo thành phố. Với mỗi khách, vòng trong đọc hết bảng đơn. Sai thường gặp: cho rằng
   `o` chỉ bị đọc một lần.
3. 20 × 20 000 = 400 000. Tạo index trên cột nối `orders (customer_id)`.
4. Đáng lo khi phải sắp rất nhiều hàng, nhất là khi chỉ lấy vài hàng đầu bằng `LIMIT`. Vài trăm hàng thì bỏ qua được.
5. Động từ là `SCAN`: đọc toàn bộ index. Chi phí vẫn tăng theo kích thước bảng. `SEARCH` mới là tra thẳng.
6. Bộ tối ưu chọn theo ước lượng. `ANALYZE` thay con số đoán bằng thống kê thật, nên cách rẻ nhất có thể khác đi.
7. `CREATE INDEX ... ON tasks (owner_id, due_on)`. Viết ngược `(due_on, owner_id)` thì không tra thẳng được theo `owner_id`.
8. Index sắp theo chuỗi gốc. Kết quả `CAST` không có trong index nên phải tính cho từng hàng.
9. Chưa kết luận được: bảng nhỏ thì `SCAN` là hợp lý. Thử trên dữ liệu có kích thước và tỷ lệ giống thật, đã `ANALYZE`.

</details>
