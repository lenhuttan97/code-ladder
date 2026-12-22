# Quiz: N+1

Trả lời mà không mở lại bài.

1. Giải thích tên gọi "N+1": số 1 là gì, N là gì?
2. Log có 1 câu lấy 200 bài viết, rồi 200 câu `SELECT * FROM users WHERE id = ?`. Mỗi vòng mạng mất 2 ms. Riêng việc đi về tốn bao lâu?
   Sau khi sửa theo lô thì còn bao lâu?
3. Vì sao nhật ký truy vấn chậm không phát hiện được N+1?
4. Lazy loading là gì, và vì sao nó che N+1 khỏi người đọc code?
5. Điền chỗ trống để khách chưa có đơn vẫn xuất hiện:
   `FROM customers AS c ____ JOIN orders AS o ON o.customer_id = c.id`
6. Khách có 4 đơn và 3 địa chỉ. Nối cả hai bảng trong một truy vấn thì ra bao nhiêu hàng? `SUM(total)` sai thế nào?
7. Đoạn này sửa N+1 nhưng có một lỗi khi không có khách nào. Lỗi gì?

   ```python
   marks = ", ".join("?" for _ in ids)
   conn.execute(f"SELECT ... WHERE customer_id IN ({marks})", ids)
   ```

8. Cột nối đã có index mà trang vẫn chậm vì N+1. Vì sao index không cứu được?
9. Làm sao để N+1 không quay lại sau khi sửa?

<details><summary>Đáp án gợi ý</summary>

1. 1 truy vấn lấy danh sách, N truy vấn cho N phần tử của danh sách.
2. 201 × 2 = 402 ms. Theo lô còn 2 truy vấn, 4 ms.
3. Từng câu đều nhanh. Vấn đề nằm ở số lượng.
4. Truy vấn chỉ chạy khi thuộc tính được đọc, nên code trông như đọc biến bình thường.
5. `LEFT`.
6. 4 × 3 = 12 hàng. Mỗi đơn lặp 3 lần nên tổng gấp ba.
7. `IN ()` rỗng: PostgreSQL và MySQL báo lỗi cú pháp. SQLite chấp nhận nhưng vẫn tốn một truy vấn thừa. Trả về sớm khi danh sách rỗng.
8. Index giảm thời gian mỗi truy vấn, còn số vòng đi về vẫn là N + 1.
9. Viết test giới hạn số truy vấn, và xem log SQL khi phát triển với dữ liệu nhiều hơn vài hàng.

</details>
