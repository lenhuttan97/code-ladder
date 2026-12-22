# Quiz: Queue, pub/sub và log

1. Với mỗi kiểu kênh, trả lời: ai nhận một tin, và đọc xong tin còn không?
2. Trong log, vì sao hai bên đọc không ảnh hưởng tới nhau?
3. Một bên mới tham gia sau khi đã có 100 tin. Nó thấy gì với queue (các tin đã được lấy hết), pub/sub và log?
4. **Đoán kết quả.** Pub/sub: X đăng ký, phát `t1`, Y đăng ký, phát `t2`. Hộp thư của X và Y có gì?
5. **Chọn.** (a) 500 video cần đổi định dạng, 4 máy. (b) Giá đổi thì web, ứng dụng và màn hình tại quán đều phải biết. (c) Lưu mọi lượt bấm để sau này phân tích.
6. Ở (b), màn hình hay mất mạng 10 phút. Pub/sub như trong bài thiếu gì? Đề xuất một cách.
7. **Tìm lỗi.** Từ khi thêm chương trình thống kê vào cùng queue với chương trình gửi thư, một nửa khách không nhận được thư. Vì sao?
8. **Tìm lỗi.** Tăng từ một lên ba worker, và mỗi khách nhận ba lá thư. Kênh đang là kiểu nào, cần kiểu nào?
9. Phát hiện công thức tính doanh thu sai từ tuần trước. Kiểu kênh nào cho tính lại, với điều kiện gì?

<details>
<summary>Đáp án gợi ý</summary>

1. Queue: một bên, hết. Pub/sub: mỗi bên đăng ký một bản, bản đó đọc xong thì hết. Log: ai cũng đọc được, tin còn tới hết thời hạn.
2. Mỗi bên có vị trí riêng, và đọc không xóa tin.
3. Queue: không có gì. Pub/sub: chỉ tin phát từ lúc đăng ký. Log: đủ 100 tin, nếu còn trong thời hạn. Sai thường gặp: nghĩ pub/sub gửi lại tin cũ.
4. X: `t1`, `t2`. Y: `t2`.
5. (a) Queue. (b) Pub/sub. (c) Log.
6. Pub/sub trong bài vẫn giữ tin trong hộp thư, nhưng nhiều hệ thống pub/sub đơn giản bỏ luôn tin khi bên nhận mất kết nối. Dùng hộp thư bền cho từng bên (mỗi bên một queue riêng), hoặc log để đọc tiếp từ vị trí cũ, hoặc cho màn hình hỏi lại giá khi có mạng.
7. Hai chương trình chia nhau tin của một queue, nên một nửa số tin về tay chương trình thống kê. Mỗi bên cần bản riêng.
8. Đang là pub/sub, cần queue: ba worker cùng lấy từ một hàng.
9. Log, nếu thời hạn giữ tin dài hơn một tuần. Đặt vị trí về lúc bắt đầu sai rồi đọc lại.

</details>
