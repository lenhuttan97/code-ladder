# Quiz: Logging

Trả lời mà không mở lại bài.

1. Chọn mức: (a) đã gửi 200 email; (b) không gửi được email cho một người, sẽ thử lại; (c) giá trị biến trong vòng lặp; (d) không kết nối được cơ sở dữ liệu khi khởi động nên phải thoát.
2. Logger, handler và formatter mỗi thứ lo việc gì?
3. Vì sao module thư viện không nên gọi `basicConfig`?
4. `logger.info("start")` không in gì. Nêu nguyên nhân có khả năng nhất.
5. `logger.error(str(error))` và `logger.exception("...")` khác nhau thế nào khi đang trong `except`?
6. Vì sao `logger.debug("data %s", data)` tốt hơn `logger.debug(f"data {data}")`?
7. Mỗi dòng log xuất hiện hai lần. Kiểm tra điều gì?
8. Dòng sau có vấn đề gì? `logger.info("login %s %s", email, password)`

<details><summary>Đáp án gợi ý</summary>

1. (a) INFO; (b) WARNING; (c) DEBUG; (d) CRITICAL.
2. Logger nhận bản ghi từ code; handler gửi đi đâu; formatter quyết định dạng chữ.
3. Nó áp đặt cấu hình lên ứng dụng, và làm lần gọi của ứng dụng mất tác dụng.
4. Chưa cấu hình, mức mặc định là WARNING.
5. `exception` kèm traceback; `error(str(error))` chỉ còn thông điệp, mất chỗ xảy ra lỗi.
6. Không dựng chuỗi khi mức DEBUG đang tắt.
7. Handler có bị gắn vào cả logger con lẫn logger gốc, hoặc gắn hai lần không.
8. Ghi mật khẩu và email vào log. Ghi `user_id` là đủ.

</details>
