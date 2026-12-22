# Quiz: MCP là gì

1. Giải thích MCP cho một người bạn chưa biết gì về lập trình, tối đa ba câu.
2. Kể ba bên trong một kết nối MCP. "Server" ở đây là máy tính hay chương trình?
3. MCP server có thể đưa ra ba loại thứ. Kể tên và cho một ví dụ mỗi loại.
4. **Tính.** 5 ứng dụng AI, 6 dịch vụ. Mỗi cặp một kiểu nối thì cần mấy bộ? Dùng chung chuẩn thì cần mấy phần? Thêm một dịch vụ thì mỗi cách tăng bao nhiêu?
5. **Phân tích.** Bạn hỏi "Tháng này tôi tiêu bao nhiêu?", AI lấy số liệu từ bảng tính chi tiêu qua MCP. Chỉ ra ba bên và kể các bước.
6. Kết nối AI với kho file câu lạc bộ có số điện thoại thành viên. Trả lời bốn câu hỏi trước khi bật và đưa ra quyết định.
7. **Tìm lỗi trong cách nghĩ.** "MCP server này chạy trên máy tôi, nên cứ cho nó đọc bệnh án của mẹ." Sai ở đâu?
8. **Tìm lỗi trong cách nghĩ.** "Nó dùng chuẩn MCP nên chắc đã được kiểm duyệt." Bạn phản hồi thế nào?
9. Bạn bật cùng lúc hai kết nối: đọc trang web bất kỳ, và gửi email. Vì sao hai cái đi cùng nhau nguy hiểm hơn từng cái riêng?

<details>
<summary>Đáp án gợi ý</summary>

1. Ví dụ: "Đó là cách nối chung giữa ứng dụng AI và các dịch vụ như lịch, file, email. Nhờ vậy mỗi bên chỉ làm phần nối một lần. Nó giống việc cả nước dùng chung một kiểu ổ cắm." Đạt khi có ý "thỏa thuận chung" và "nối với bên ngoài".
2. Ứng dụng AI, MCP server, dịch vụ thật. Server là một chương trình, chạy ở xa hoặc trên máy bạn.
3. Công cụ (tạo lịch hẹn), tài nguyên (nội dung một file), mẫu prompt (câu lệnh soạn sẵn để tóm tắt cuộc họp).
4. 5 × 6 = 30 bộ; 5 + 6 = 11 phần. Thêm một dịch vụ: tăng 5 bộ so với tăng 1 phần.
5. Ứng dụng chat; server cho bảng tính; bảng tính chi tiêu. Ứng dụng biết server có công cụ gì; mô hình chọn công cụ đọc bảng; ứng dụng gửi yêu cầu, có thể hỏi bạn; server lấy số liệu trả về; mô hình trả lời. Nên nhờ bảng tính cộng rồi so lại, vì đây là phép tính (bài 003).
6. Ai viết: chọn bản của chính kho file hoặc ứng dụng AI. Quyền: chỉ đọc, chỉ thư mục cần. Dữ liệu đi đâu: tới mô hình trên đám mây, nên số điện thoại thành viên không được đi cùng. Nội dung người lạ: thành viên nào cũng tải file lên được, nên có. Quyết định hợp lý: xin phép nhóm, để danh sách số điện thoại ở thư mục khác, chỉ bật quyền đọc cho thư mục cần.
7. Server ở trên máy nhưng nội dung nó đọc được đưa vào mô hình, thường ở trên đám mây. Bệnh án của người khác là thông tin "đèn đỏ" ở bài 009.
8. Chuẩn chỉ quy định cách nói chuyện. Ai cũng viết được một MCP server. Vẫn phải xem ai viết và nó xin quyền gì.
9. Trang web có thể giấu chỉ dẫn lạ, còn kết nối email cho phép gửi dữ liệu ra ngoài. Ghép lại thì một trang web lạ có thể khiến AI gửi thông tin của bạn đi.

</details>
