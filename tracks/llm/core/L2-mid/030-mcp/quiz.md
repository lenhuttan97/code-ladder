# Quiz: MCP

Trả lời mà không mở lại bài.

1. Host, client, server: ai quyết định mô hình được dùng công cụ nào?
2. Tool khác resource thế nào?
3. SDK Python lấy schema và mô tả của một tool từ đâu?
4. Trong đặc tả 2026-07-28, client biết và báo phiên bản giao thức bằng cách nào?
5. Tool gặp đơn không tồn tại. Client nhận được gì?
6. Server stdio có `print("loaded")` ở đầu file. Chuyện gì có thể xảy ra? Sửa thế nào?
7. Bạn nối một server bên thứ ba. Nêu hai biện pháp trước khi cho mô hình dùng.
8. MCP server có gọi mô hình không?

<details><summary>Đáp án gợi ý</summary>

1. Host.
2. Tool là hành động mô hình xin gọi; resource là dữ liệu để đọc.
3. Type hint và docstring.
4. Ghi trong `_meta` của từng request; không còn bắt tay `initialize`. Sai hay gặp: nói về `initialize`.
5. Kết quả có `isError: true` kèm thông báo, không phải server sập.
6. Dòng đó nằm trên stdout, client đọc phải thứ không phải JSON. Ghi ra stderr.
7. Danh sách cho phép, người duyệt thao tác ghi, quyền tối thiểu, kiểm tra nguồn gốc.
8. Không, trong mô hình của bài; host gọi mô hình.

</details>
