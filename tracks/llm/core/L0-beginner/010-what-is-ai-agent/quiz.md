# Quiz: AI agent là gì

1. Câu hỏi nào giúp phân biệt chatbot, quy trình cố định và agent? Trả lời câu đó cho từng loại.
2. Không nhìn bài, vẽ vòng lặp của agent. Vòng lặp dừng khi nào?
3. Mô hình chỉ viết ra chữ. Vậy ai thật sự gửi email khi agent "gửi email"?
4. Nêu hai câu hỏi để biết một hành động có cần người duyệt không.
5. **Phân loại.** (a) Mỗi sáng lấy tin thời tiết rồi gửi vào nhóm. (b) Hỏi cách gấp áo. (c) Giao tìm lý do trang web chậm, hệ thống tự đo và thử tiếp.
6. **Viết.** Ba vòng nghĩ – làm – xem đầu tiên cho việc "tìm vé xe về quê rẻ nhất chiều thứ Sáu".
7. Với việc ở câu 6, agent phải dừng hỏi bạn ở đâu?
8. Agent đọc hộp thư để tóm tắt. Vì sao không nên cấp luôn quyền gửi thư?
9. **Tìm lỗi trong cách nghĩ.** "Agent báo đã sao lưu xong, nên tôi xóa bản gốc." Thiếu bước nào?
10. **Tìm lỗi trong cách nghĩ.** "Tôi bật chế độ hỏi duyệt mọi thứ, nên tuyệt đối an toàn." Khi nào điều này không còn đúng?

<details>
<summary>Đáp án gợi ý</summary>

1. "Ai chọn bước tiếp theo?" Chatbot: bạn. Quy trình cố định: người lập trình, từ trước. Agent: mô hình, dựa trên điều vừa thấy.
2. Nghĩ, dùng công cụ, xem kết quả, quay lại. Dừng khi đạt mục tiêu, cần hỏi người, hoặc chạm giới hạn.
3. Ứng dụng. Mô hình chỉ viết ra yêu cầu dùng công cụ; ứng dụng thực hiện, nên cũng là nơi đặt được bước duyệt.
4. Có rút lại được không? Có ảnh hưởng tới người khác, tiền hoặc dữ liệu riêng không?
5. (a) Quy trình cố định: ngày nào cũng cùng các bước. (b) Chatbot. (c) Agent: đo xong mới biết thử gì tiếp. Sai thường gặp: coi (a) là agent vì nó chạy tự động.
6. Ví dụ: nghĩ cần danh sách nhà xe, tìm web, thấy ba nhà xe; nghĩ cần giá và giờ, mở từng trang, thấy giá và một nhà xe hết vé; nghĩ cần so hai nhà xe còn lại, tính cả phí, thấy nhà xe rẻ nhất chạy lúc 13 giờ. Đạt khi vòng sau dựa vào điều vòng trước thấy được.
7. Trước khi đặt và trả tiền; và khi có lựa chọn thuộc về bạn, ví dụ xe rẻ nhất chạy lúc bạn còn đang làm.
8. Trong thư có thể giấu chỉ dẫn lạ. Agent chỉ đọc thì cùng lắm tóm tắt sai; có thêm quyền gửi thì nó có thể gửi thông tin của bạn đi.
9. Mở bản sao ra kiểm tra. Lời báo của agent là chữ do mô hình viết, và xóa bản gốc thì không rút lại được.
10. Khi bạn bấm đồng ý mà không đọc, hoặc khi thông báo không cho thấy rõ gửi gì, cho ai.

</details>
