# Quiz: Lỗi tiến trình và tắt êm

Trả lời mà không mở lại bài.

1. Mã thoát 0 và khác 0 có ý nghĩa gì với Docker hay script gọi chương trình?
2. Vì sao không nên chạy tiếp sau `uncaughtException`?
3. `process.exit(1)` và `process.exitCode = 1` khác nhau thế nào?
4. Xếp đúng thứ tự: đóng cơ sở dữ liệu; ngừng nhận request mới; chờ request đang chạy; hẹn giờ thoát cưỡng bức.
5. Triển khai bản mới lúc nào cũng có vài khách báo lỗi. Nghi ngờ điều gì?
6. `server.close()` gọi rồi mà tiến trình mãi không thoát. Nêu hai nguyên nhân.
7. Vì sao cái hẹn giờ cưỡng bức có `.unref()`?
8. `SIGTERM`, `SIGINT` và `SIGKILL`: cái nào không bắt được?

<details><summary>Đáp án gợi ý</summary>

1. 0 là thành công; khác 0 là thất bại, công cụ có thể khởi động lại hoặc dừng quy trình.
2. Trạng thái không còn đáng tin; có thể tiếp tục ghi dữ liệu hỏng.
3. `exit` cắt ngang ngay; `exitCode` chỉ đặt mã và để việc dở chạy xong.
4. Hẹn giờ; ngừng nhận; chờ; đóng cơ sở dữ liệu.
5. Không xử lý `SIGTERM`: request đang chạy bị cắt.
6. Kết nối keep-alive đang rảnh, `setInterval` chưa xóa, request treo, hoặc kết nối cơ sở dữ liệu chưa đóng.
7. Để nó không giữ tiến trình sống khi mọi việc đã xong.
8. `SIGKILL`.

</details>
