# Quiz: MVCC và WAL

Trả lời mà không mở lại bài.

1. Trong MVCC, câu `UPDATE` làm gì với giá trị cũ?
2. Một phiên bản có "tạo bởi 4, thay bởi 9". Giao dịch có ảnh chụp `{1, 4, 7}` có thấy nó không? Vì sao?
3. Báo cáo bắt đầu lúc 9:00, một đơn hàng commit lúc 9:01. Ở mức snapshot, báo cáo đọc lúc 9:02 có thấy đơn đó không?
4. Vì sao một giao dịch bỏ quên làm bảng phình to, dù nó chỉ đọc?
5. "Nhờ MVCC, hai người cùng trừ kho một mặt hàng không bao giờ xung đột." Sai ở đâu?
6. WAL yêu cầu điều gì phải xảy ra trước khi báo commit thành công?
7. Đĩa có `{a: 5, b: 5}`. Nhật ký: `set a 3`, `set b 7`, `commit`, `set a 0`, rồi sập. Trạng thái sau phục hồi là gì?
8. Vì sao ghi vào nhật ký nhanh hơn ghi thẳng vào các trang dữ liệu, dù cuối cùng phải ghi cả hai?
9. Checkpoint dùng để làm gì?

<details><summary>Đáp án gợi ý</summary>

1. Giữ lại phiên bản cũ, đánh dấu ai thay thế nó, và thêm phiên bản mới.
2. Có. Người tạo (4) nằm trong ảnh chụp, người thay (9) thì không.
3. Không. Ảnh chụp cố định từ 9:00. Ở `READ COMMITTED` thì có, vì mỗi câu lệnh chụp lại.
4. Cơ sở dữ liệu phải giữ các phiên bản cũ mà ảnh chụp đó có thể cần, nên không dọn được.
5. MVCC tách người đọc khỏi người ghi. Hai người ghi cùng hàng vẫn xung đột: chờ nhau hoặc một bên phải chạy lại.
6. Các bản ghi của giao dịch, gồm bản ghi `commit`, đã nằm trên đĩa trong nhật ký. Sai thường gặp: "trang dữ liệu đã ghi xong".
7. `{a: 3, b: 7}`. `set a 0` không có `commit` nên bị bỏ.
8. Nhật ký chỉ nối vào cuối một file. Các trang dữ liệu nằm rải rác, và có thể gom nhiều thay đổi rồi ghi một lần sau đó.
9. Đưa thay đổi xuống trang dữ liệu, nhờ đó nhật ký cũ không còn cần cho phục hồi và lần phục hồi sau ngắn hơn.

</details>
