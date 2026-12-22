# Quiz: Retry và backoff

1. Lỗi tạm thời và vĩnh viễn khác nhau thế nào? Mỗi loại hai ví dụ.
2. Tính lịch chờ với base 3, trần 30, sáu lần đầu.
3. Jitter giải quyết vấn đề gì mà backoff chưa giải quyết?
4. Vì sao thao tác được thử lại phải idempotent?
5. Trả tin về hàng kèm độ trễ hơn `sleep` trong consumer ở điểm nào?
6. **Đoán kết quả.** Dịch vụ hồi phục ở giây 10. Backoff 1, 2, 4, 8, ... không jitter, xử lý tức thì. Lần thử nào thành công, ở giây mấy?
7. **Tìm lỗi.** Mã 400 được thử lại 10 lần mỗi tin. Sửa gì?
8. **Tìm lỗi.** Dịch vụ vừa hồi phục là sập lại, đúng theo chu kỳ. Nghĩ tới điều gì?
9. Hết số lần thử thì làm gì với tin nhắn?
10. Người dùng đang chờ trên màn hình. Lịch chờ 1, 2, 4, 8, 16 giây có hợp không?

<details>
<summary>Đáp án gợi ý</summary>

1. Tạm thời: thử lại có thể được (503, quá giờ). Vĩnh viễn: thử bao nhiêu cũng hỏng (sai định dạng, 404).
2. 3, 6, 12, 24, 30, 30.
3. Các client cùng lỗi sẽ cùng gọi lại một lúc; jitter trải chúng ra.
4. Lần "hỏng" có thể đã làm xong mà chỉ mất phản hồi.
5. Consumer rảnh để làm tin khác trong lúc chờ.
6. Thử ở giây 0, 1, 3, 7, 15: lần 5, giây 15.
7. Coi 4xx (trừ 429) là lỗi vĩnh viễn.
8. Mọi client gọi lại cùng lúc: thiếu jitter.
9. Chuyển sang dead letter để xem và xử lý lại, không vứt.
10. Không, họ chờ tới 31 giây. Thử lại ít, nhanh, rồi báo lỗi; hoặc chuyển thành việc chạy nền.

</details>
