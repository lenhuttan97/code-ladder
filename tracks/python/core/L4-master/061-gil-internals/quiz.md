# Quiz: GIL bên trong

Trả lời mà không mở lại bài.

1. GIL sinh ra để bảo vệ cái gì? Nêu một chuyện hỏng cụ thể nếu bỏ nó đi mà không thay bằng gì.
2. Kể hai lúc một thread nhả GIL.
3. Đoán kết quả: 4 thread, mỗi thread tính 1 giây bằng Python thuần, bản thường. Khoảng bao nhiêu giây? Còn nếu mỗi thread `sleep(1)`?
4. Đoạn `if stock.left > 0: stock.left -= 1` chạy trên hai thread, có GIL. An toàn không? Vì sao?
5. Bản free-threaded có phải là mặc định của Python 3.14 không? Dùng nó thế nào?
6. Nêu hai cái giá của bản free-threaded.
7. Bạn chạy `python3.14t` nhưng 4 thread vẫn không nhanh hơn. Kiểm tra điều gì đầu tiên?
8. Vì sao bốn thread gọi API nhanh gần gấp bốn dù có GIL?

<details><summary>Đáp án gợi ý</summary>

1. Trạng thái bên trong trình thông dịch, nhất là số đếm tham chiếu. Đếm sai thì đối tượng bị hủy khi vẫn đang được dùng.
2. Khi chờ I/O (hoặc trong thư viện C có nhả), và khi thread khác xin sau khoảng 5 ms.
3. Khoảng 4 giây hoặc hơn; khoảng 1 giây.
4. Không. Kiểm tra và trừ là nhiều lệnh, thread khác có thể chen giữa. Sai thường gặp: nghĩ GIL bảo vệ cả đoạn code.
5. Không. Là bản cài riêng, ví dụ `uv run --python 3.14t`.
6. Code một thread chậm hơn (tài liệu 3.14 nói khoảng 5–10%), tốn bộ nhớ hơn, thư viện C phải hỗ trợ.
7. `sys._is_gil_enabled()`: một thư viện C chưa hỗ trợ có thể đã bật lại GIL.
8. Trong lúc chờ mạng, thread nhả GIL nên các thread khác chạy tiếp.

</details>
