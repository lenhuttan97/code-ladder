# Quiz: Mini-project đơn hàng

Trả lời mà không mở lại bài.

1. Vì sao `order_items` lưu `unit_price` dù `products` đã có `price`?
2. Đơn có ba món, món thứ ba hết hàng. Mô tả trạng thái của `orders`, `order_items` và `products` sau
   khi hàm đặt hàng ném lỗi. Điều gì bảo đảm trạng thái đó?
3. Viết một lệnh `UPDATE` vừa kiểm tra còn đủ hàng vừa trừ kho. Làm sao biết nó có thành công?
4. Hai khách cùng mua món cuối cùng. Giải thích vì sao cách "`SELECT` rồi `UPDATE`" có thể bán một món
   hai lần.
5. Hàm hủy đơn thiếu điều kiện `AND status = 'paid'`. Lỗi gì xảy ra khi người dùng bấm "Hủy" hai lần?
6. Truy vấn sau cho doanh thu cao hơn thực tế. Tìm lỗi:

   ```sql
   SELECT SUM(order_totals.total)
   FROM order_totals
   JOIN order_items ON order_items.order_id = order_totals.order_id;
   ```

7. Index nào phục vụ "5 đơn mới nhất của khách này"? Vì sao thứ tự cột quan trọng?
8. Một test chỉ có `assertRaises(OrderError)` cho đơn thiếu hàng. Nó bỏ sót lỗi nào?
9. Vì sao không nhận giá sản phẩm từ trình duyệt gửi lên?

<details><summary>Đáp án gợi ý</summary>

1. Đó là giá lúc bán. Giá hiện tại có thể đổi, còn hóa đơn cũ thì không được đổi.
2. Cả ba bảng y như trước khi gọi hàm. Mọi lệnh nằm trong một giao dịch và lỗi dẫn tới `ROLLBACK`.
3. `UPDATE products SET stock = stock - ? WHERE id = ? AND stock >= ?`; thành công khi `rowcount == 1`.
4. Cả hai đọc `stock = 1` trước khi ai ghi, nên cả hai cùng thấy đủ hàng và cùng ghi `stock = 0`.
5. Kho được cộng lại hai lần, nhiều hơn số hàng thật.
6. Mỗi đơn lặp lại theo số món, nên tổng bị cộng nhiều lần. Bỏ `JOIN`.
7. `(customer_id, ordered_on)`: cột lọc bằng đứng trước, cột sắp xếp đứng sau. Đảo lại thì không tra
   thẳng tới khách được.
8. Hàm ném lỗi nhưng kho đã bị trừ hoặc đơn dở dang vẫn được lưu. Phải so dữ liệu trước và sau.
9. Người dùng sửa được mọi thứ trình duyệt gửi, nên có thể tự đặt giá. Giá phải lấy từ cơ sở dữ liệu.

</details>
