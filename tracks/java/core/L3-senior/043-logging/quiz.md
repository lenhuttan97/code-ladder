# Quiz: Logging

Trả lời mà không mở lại bài.

1. SLF4J và Logback khác nhau thế nào? Code của bạn nên `import` cái nào?
2. Chọn mức: khách nhập sai mật khẩu; không kết nối được database; đơn hàng được tạo; giá trị biến trong vòng lặp.
3. `log.debug("data: {}", loadReport())` khi `DEBUG` tắt: `loadReport` có chạy không?
4. Viết dòng log cho lỗi `e` khi lưu đơn 42 mà vẫn có stack trace.
5. MDC dùng để làm gì? Quên `clear` trong thread pool thì sao?
6. Người dùng đặt tên có ký tự xuống dòng. Kẻ xấu làm được gì với file log?
7. Vì sao không ghi cả mật khẩu nhập **sai**?
8. Một lỗi xuất hiện năm lần trong log với năm stack trace giống nhau. Vì sao, sửa thế nào?

<details><summary>Đáp án gợi ý</summary>

1. SLF4J là interface, Logback là phần thực hiện. Import SLF4J.
2. `WARN` (hoặc `INFO`); `ERROR`; `INFO`; `DEBUG`.
3. Có. Chỉ việc ghép chuỗi được hoãn.
4. `log.error("could not save order {}", 42, e)`.
5. Gắn dữ liệu như mã request vào mọi dòng của luồng. Quên thì request sau mang mã của request trước.
6. Tạo dòng log giả để đánh lạc hướng.
7. Thường gần giống mật khẩu thật, hoặc là mật khẩu ở trang khác.
8. Mỗi tầng vừa ghi vừa ném lại. Chỉ ghi ở nơi xử lý cuối cùng.

</details>
