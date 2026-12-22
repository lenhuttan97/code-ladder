# Quiz: Mini-project job gửi email

1. Vì sao trang web không gửi email trực tiếp trong lúc xử lý đăng ký?
2. Kể bốn nhánh kết quả của `handle_next`, mỗi nhánh ack hay reject?
3. Nhớ id trước hay sau khi gửi email? Mỗi cách hỏng thế nào?
4. Vì sao `send_email` được đưa vào constructor?
5. Khe hở nào vẫn còn dù code đúng? Thu hẹp bằng cách nào?
6. **Đoán kết quả.** Dịch vụ hồi phục ở giây 4, `MAX_ATTEMPTS = 4`, chờ 1, 2, 4 giây. Email được gửi ở giây nào, lần thử mấy?
7. **Tìm lỗi.** `run()` không bao giờ kết thúc sau khi bạn thêm một nhánh `return`. Kiểm tra gì?
8. **Tìm lỗi.** Khách đăng ký lại không nhận email. Khóa bỏ trùng đang là gì?
9. Redrive một tin với id **mới** thì có rủi ro gì?
10. Đổi từ broker trong bộ nhớ sang RabbitMQ: phần nào của `EmailJob` giữ nguyên?

<details>
<summary>Đáp án gợi ý</summary>

1. Email chậm và có thể hỏng; người dùng không phải chờ, và lỗi email không làm hỏng việc đăng ký.
2. Trùng: ack. Đã gửi: ack. Thử lại: reject kèm độ trễ. Dead letter: ack sau khi đã chuyển.
3. Sau. Trước thì chết giữa chừng là mất email; sau thì thỉnh thoảng trùng.
4. Để đưa bản giả vào kiểm tra từng loại lỗi, và đổi dịch vụ mà không sửa job.
5. Chết giữa lúc gửi xong và lúc nhớ id. Gửi kèm khóa để dịch vụ email tự bỏ trùng.
6. Thử ở giây 0, 1, 3, 7: gửi được ở giây 7, lần 4.
7. Nhánh đó có ack hoặc reject chưa.
8. Địa chỉ email; phải là id của sự kiện đăng ký.
9. Nếu email thật ra đã gửi rồi thì sẽ gửi lần nữa.
10. Các quyết định: bỏ trùng, phân loại lỗi, giới hạn lượt. Chỉ thay cách nhận, ack, trả lại tin.

</details>
