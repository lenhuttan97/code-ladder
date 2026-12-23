# Quiz: trade-off kiến trúc

Trả lời mà không mở lại bài.

1. Kể thứ tự các bậc từ đơn giản tới phức tạp.
2. Chatbot trả lời từ 2 trang tài liệu. Bạn bắt đầu bằng gì?
3. Vì sao cache không giúp một phần đầu 200 token trên Claude Haiku 5.5?
4. Recall top 3 là 90%. Mô hình trả lời đúng tối đa bao nhiêu phần trăm nếu chỉ dựa vào 3 mục đó?
5. Lấy số điện thoại từ biểu mẫu có định dạng cố định: dùng gì?
6. Máy $1000 mỗi tháng, API $0.001 mỗi request. Hòa vốn ở đâu?
7. Khi nào chọn agent thay vì workflow?
8. Một đồng nghiệp muốn fine-tune để mô hình nhớ bảng giá thay đổi hằng tuần. Bạn nói gì?

<details><summary>Đáp án gợi ý</summary>

1. Code, một lần gọi mô hình, RAG, workflow, agent, fine-tune hoặc tự host.
2. Nhét cả tài liệu vào prompt và chạy eval.
3. Dưới độ dài tối thiểu được cache (512 token).
4. Khoảng 90%: câu nào thiếu mục đúng thì không có căn cứ để trả lời.
5. Code (regex, kiểm tra định dạng).
6. 1 triệu request mỗi tháng.
7. Khi không biết trước số bước và thứ tự.
8. Đưa bảng giá vào qua RAG hoặc công cụ. Sai thường gặp: nghĩ fine-tune là cách nạp kiến thức.

</details>
