# Quiz: INNER JOIN

1. Vì sao không lưu luôn tên và số điện thoại khách trong mỗi đơn hàng?
2. Khóa ngoại là gì? Trong `orders` và `customers`, cột nào là khóa ngoại?
3. `customers` có 5 người, trong đó 2 người chưa có đơn; `orders` có 8 đơn, đơn nào cũng
   có khách. `JOIN` theo khóa cho mấy dòng?
4. `ON` và `WHERE` khác nhau về nhiệm vụ thế nào?
5. Điền: `SELECT p.name, s.name FROM products AS p JOIN suppliers AS s ON ____;` biết
   `products` có cột `supplier_id`.
6. **Đoán kết quả.** `a(id)` có 1, 2; `b(a_id)` có 1, 1, 3.
   ```sql
   SELECT a.id FROM a JOIN b ON b.a_id = a.id;
   ```
7. **Tìm lỗi.** `ambiguous column name: id` nghĩa là gì?
8. **Tìm lỗi.** `orders` có 100 dòng, `customers` có 50 dòng, truy vấn nối ra 5000 dòng.
   Nguyên nhân?
9. Cần tên khách cho từng món trong `order_items`, bảng này chỉ có `order_id`. Nối những
   bảng nào, theo thứ tự nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Thông tin bị lặp; đổi số điện thoại phải sửa nhiều chỗ, sót một chỗ là dữ liệu mâu
   thuẫn.
2. Cột chứa giá trị khóa chính của bảng khác: `orders.customer_id`.
3. 8, mỗi đơn một dòng. Người chưa có đơn không xuất hiện. Đáp án sai thường gặp: 5 hoặc
   13.
4. `ON` nói dòng nào ghép với dòng nào; `WHERE` lọc các dòng đã ghép.
5. `s.id = p.supplier_id`.
6. `1`, `1`. Dòng 1 khớp hai lần; 2 và 3 không có cặp.
7. Nhiều bảng cùng có cột `id`. Ghi rõ `orders.id` hoặc `customers.id`.
8. Thiếu điều kiện `ON`, mỗi đơn ghép với mọi khách: 100 × 50.
9. `order_items` → `orders` (theo `order_id`) → `customers` (theo `customer_id`).

</details>
