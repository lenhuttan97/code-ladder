# Quiz: Test với node:test

Trả lời mà không mở lại bài.

1. Vì sao `createOrderService` nhận `mailer` và `now` làm tham số?
2. Nên mock thứ nào: hàm tính thuế trong cùng dự án, API thanh toán, `Date`, `Math.random`? Vì sao?
3. Viết dòng kiểm tra "email được gửi đúng một lần, tới `a@b.c`".
4. Test đơn hết hàng chỉ có `assert.rejects`. Nó bỏ sót điều gì?
5. Test một hàm đợi 5 phút mà không phải chờ 5 phút: làm thế nào?
6. Vì sao dùng `listen(0)` thay vì `listen(3000)` trong test?
7. Hai test đạt khi chạy riêng nhưng hỏng khi chạy cùng nhau. Nguyên nhân thường gặp?
8. Độ phủ 100% có nghĩa là không còn bug không? Cho ví dụ.

<details><summary>Đáp án gợi ý</summary>

1. Để test đưa vào bản giả, và để kết quả không phụ thuộc giờ thật.
2. API thanh toán, `Date`, `Math.random`: ở ranh giới hoặc không đoán trước được. Hàm tính thuế thì dùng thật.
3. `assert.equal(mailer.send.mock.callCount(), 1); assert.equal(mailer.send.mock.calls[0].arguments[0], 'a@b.c');`
4. Đơn có thể vẫn được lưu hoặc email vẫn được gửi.
5. Bật `mock.timers` rồi `tick(5 * 60_000)`.
6. Cổng cố định dễ bị chiếm khi chạy nhiều test hoặc khi server đang mở.
7. Dùng chung trạng thái.
8. Không. Dòng được chạy nhưng kết quả sai không ai kiểm tra, hoặc thiếu hẳn một trường hợp cần xử lý.

</details>
