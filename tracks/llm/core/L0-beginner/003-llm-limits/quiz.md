# Quiz: Giới hạn của LLM

1. Mốc kiến thức (knowledge cutoff) là gì? Cho một ví dụ câu hỏi mà mốc này gây vấn đề.
2. Hallucination là gì? Vì sao một mô hình đoán chữ kế tiếp lại có thể bịa ra một trích dẫn nghe rất thật?
3. Cửa sổ ngữ cảnh gồm những gì? Điều gì xảy ra khi tài liệu đưa vào quá dài?
4. Điền vào chỗ trống: Để giảm rủi ro khi việc phụ thuộc thông tin mới, bạn có thể ____ thông tin đó vào cuộc trò chuyện, hoặc dùng công cụ cho phép ____.
5. RAG nhằm mục đích gì? Nói ngắn gọn bằng lời của bạn.
6. **Phân loại.** Mỗi tình huống thuộc giới hạn nào (mốc kiến thức, hallucination, cửa sổ ngữ cảnh, toán và suy luận)? (a) Đường dẫn bài báo không tồn tại. (b) Tính lãi kép nhiều lần gửi thêm ra số sai. (c) Trả lời theo quy định cũ dù đã có quy định mới. (d) Hợp đồng 200 trang, hỏi điều khoản đầu và bị nhầm.
7. **Tìm lỗi trong cách nghĩ.** Một bạn nói: "Chatbot trả lời rất chắc chắn nên tôi tin luôn." Sai ở đâu và nên làm gì?
8. **Tìm lỗi trong cách nghĩ.** Một bạn nói: "Nếu câu trả lời sai thì cứ hỏi lại, lần sau nó sẽ đúng." Nhận xét câu này.
9. Bạn cần con số chính xác cho báo cáo từ một phép tính nhiều bước. Nêu hai cách giảm rủi ro.
10. Vì sao nói biết giới hạn của AI không có nghĩa là không nên dùng nó?

<details>
<summary>Đáp án gợi ý</summary>

1. Thời điểm sau đó mô hình không còn kiến thức tích hợp sẵn vì dữ liệu huấn luyện dừng ở đó. Ví dụ: hỏi giá vàng hôm nay, kết quả hôm qua hoặc tin mới ban hành.
2. Hallucination là nói sai một cách tự tin, nghe hợp lý. Mô hình đoán chữ kế tiếp nghe hợp lý, không có bước kiểm tra sự thật, nên có thể ghép tên và số trang thành một trích dẫn không có thật.
3. Gồm lịch sử trò chuyện và tài liệu đã đưa. Khi quá dài, một phần thông tin có thể không được xét tới hoặc bị bỏ sót.
4. đưa; tra cứu.
5. Kết nối mô hình với nguồn kiến thức bên ngoài để câu trả lời dựa trên nguồn thật, giảm bịa.
6. (a) hallucination; (b) toán và suy luận; (c) mốc kiến thức; (d) cửa sổ ngữ cảnh.
7. Giọng chắc chắn không chứng minh đúng. Nên kiểm chứng các chi tiết quan trọng bằng nguồn đáng tin.
8. Hỏi lại có thể cho câu trả lời khác nhưng không đảm bảo đúng hơn. Nên đưa thông tin đúng vào hoặc kiểm chứng bằng nguồn ngoài. Đáp án sai thường gặp: "hỏi lại là đủ".
9. Hai trong các cách: yêu cầu trình bày từng bước; chia phép tính thành phần nhỏ; kiểm tra bằng máy tính hoặc bảng tính.
10. Biết giới hạn giúp biết lúc nào cần kiểm tra, nhờ đó dùng AI hiệu quả và an toàn hơn thay vì tin hết hoặc bỏ hẳn.

</details>
