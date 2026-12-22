# Quiz: Kho hàng có test

Trả lời mà không mở lại bài.

1. Vì sao điều kiện "còn đủ hàng" nằm trong câu `UPDATE` chứ không phải trong một câu `SELECT` trước đó?
2. `rowcount == 0` sau `UPDATE` có thể do những nguyên nhân nào? Code phân biệt bằng cách nào?
3. Vì sao ghi log sau khi khối `with self._conn` kết thúc?
4. Lợi ích của lớp cha `InventoryError` là gì?
5. Test nào bắt được lỗi "ném lỗi nhưng kho vẫn bị trừ"?
6. Mọi test dùng `:memory:` đều đạt, nhưng dữ liệu mất khi mở lại chương trình. Thiếu test gì?
7. Mức cảnh báo là 5. Nên test cảnh báo ở những số lượng nào?
8. Vì sao `Product` là `frozen=True`?

<details><summary>Đáp án gợi ý</summary>

1. Giữa hai câu lệnh, người khác có thể lấy mất hàng. Một câu lệnh thì không ai chen vào được.
2. Sản phẩm không tồn tại hoặc không đủ hàng. Gọi `get`, nó ném `UnknownProduct` nếu không có.
3. Giao dịch có thể bị hủy; log không được kể về việc chưa xảy ra.
4. Nơi gọi bắt mọi lỗi đã lường trước bằng một dòng, còn bug thì không bị nuốt.
5. Test kiểm tra số lượng và lịch sử sau khi bị từ chối.
6. Test dùng file thật, đóng rồi mở lại.
7. 6 (chưa cảnh báo) và 5 (có cảnh báo).
8. Nó là ảnh chụp; sửa nó không làm đổi cơ sở dữ liệu nên dễ gây hiểu nhầm.

</details>
