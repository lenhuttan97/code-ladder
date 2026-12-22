# Quiz: Mini-project thanh toán

1. `Order` biết gì về ví điện tử? Vì sao như vậy là tốt?
2. Vì sao dùng enum ba giá trị thay cho `boolean paid`?
3. `PaymentException` là checked, `IllegalStateException` là unchecked. Giải thích lựa chọn đó.
4. Trong `pay`, vì sao `catch` xong lại `throw e`?
5. **Đoán kết quả.** Đơn 50000, trả bằng ví 60000, rồi gọi `pay` lần nữa bằng tiền mặt. Trạng thái và điều gì xảy ra?
6. **Tìm lỗi.** Khách hết tiền trong ví mà đơn vẫn `PAID`. Hai dòng nào bị đảo?
7. **Tìm lỗi.** `overridden method does not throw IOException`. Xử lý thế nào trong lớp thanh toán qua mạng?
8. Thêm "thẻ quà tặng". Liệt kê file phải tạo và file phải sửa.
9. `FallbackPayment` vừa chứa vừa implement `PaymentMethod`. Lợi ích gì?
10. Muốn kiểm tra `Order` mà không thu tiền thật, bạn làm thế nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Không gì cả, chỉ biết `PaymentMethod`. Đổi hay thêm cách trả không ảnh hưởng `Order`.
2. Phân biệt được "chưa trả" với "trả hỏng", và thêm trạng thái sau này dễ hơn.
3. Ví hết tiền là chuyện chỗ gọi phải xử lý nên trình biên dịch nên nhắc; trả hai lần là lỗi code, phải sửa code.
4. Đơn ghi lại `FAILED`, còn chỗ gọi vẫn cần biết để báo khách.
5. Lần đầu `PAID`. Lần sau ném `IllegalStateException`, không thu thêm tiền, trạng thái vẫn `PAID`.
6. `status = PAID` đứng trước `method.charge(...)`.
7. Bắt `IOException` bên trong, ném `PaymentException` với nội dung dễ hiểu.
8. Tạo `GiftCardPayment`; chỉ sửa chỗ tạo đối tượng để đưa nó vào.
9. Ghép được nhiều cách trả mà chỗ gọi vẫn thấy một `PaymentMethod`.
10. Đưa vào một bản giả như `RecordingPayment` rồi xem nó ghi lại gì.

</details>
