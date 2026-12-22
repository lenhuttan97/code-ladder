# Quiz: AI tạo sinh là gì

1. Điền vào chỗ trống: AI học các mẫu từ ____ để đưa ra dự đoán hoặc quyết định.
2. Cho một ví dụ về việc của AI truyền thống và một ví dụ về việc của AI tạo sinh, không dùng ví dụ trong bài.
3. Kể ba yếu tố đã làm AI tạo sinh bùng nổ. Mỗi yếu tố đóng vai trò gì?
4. Transformer ra đời năm nào? Nó giúp được việc gì?
5. LLM là viết tắt của gì? LLM khác AI tạo sinh nói chung ở điểm nào?
6. **Phân loại.** Mỗi việc sau là AI truyền thống hay AI tạo sinh? (a) Viết một bài thơ về mùa thu. (b) Đoán một giao dịch thẻ có gian lận không. (c) Tóm tắt báo cáo 20 trang thành 5 dòng. (d) Từ mô tả, viết đoạn mã chương trình.
7. **Tìm lỗi trong cách nghĩ.** Một bạn nói: "AI tạo sinh chỉ là công cụ tìm kiếm cho nhanh." Bạn sửa câu này thế nào?
8. **Tìm lỗi trong cách nghĩ.** Một bạn nói: "Chỉ cần thuật toán transformer là có ChatGPT, dữ liệu và chip không quan trọng." Sai ở đâu?
9. **Tìm lỗi trong cách nghĩ.** Một bạn nói: "AI luôn chọn lựa chọn có xác suất cao nhất." Bạn sửa câu này thế nào? Cho một ví dụ minh họa.
10. Một bộ lọc thư rác cho xác suất "thư rác" là 80%, "không phải thư rác" là 20%. Nếu ngưỡng là 90% thì email bị xử lý thế nào? Nếu ngưỡng là 50% thì sao?
11. **Đọc bảng xác suất.** Với câu "Tôi đang uống ___", mô hình cho xác suất: cà phê 55%, trà 30%, nước 15%. (a) Greedy decoding chọn token nào? (b) Nếu bốc theo xác suất (sampling), "trà" được chọn khoảng bao nhiêu phần trăm số lần?
12. Vì sao câu trả lời nghe rất tự tin, hoặc có xác suất do mô hình đưa ra rất cao, vẫn có thể sai?

<details>
<summary>Đáp án gợi ý</summary>

1. dữ liệu (ví dụ đã học).
2. Ví dụ hợp lệ: truyền thống là lọc thư rác, nhận diện khuôn mặt để mở khóa điện thoại; tạo sinh là viết email mới, vẽ ảnh theo mô tả. Đáp án sai thường gặp: coi "tìm thông tin có sẵn" là tạo sinh.
3. Kiến trúc transformer (2017: nhận đoạn văn dài, tính song song tốt nên huấn luyện nhanh hơn); dữ liệu (văn bản để mô hình học, không cần gắn nhãn từng câu); phần cứng (GPU để tính trên lượng dữ liệu lớn).
4. Năm 2017; giúp xử lý các đoạn văn dài, chú ý tới quan hệ giữa các từ.
5. Large language model, mô hình ngôn ngữ lớn. LLM chỉ là loại làm việc với chữ; AI tạo sinh còn gồm ảnh, âm thanh, mã chương trình.
6. (a) tạo sinh; (b) truyền thống; (c) tạo sinh (nội dung mới là bản tóm tắt); (d) tạo sinh.
7. Công cụ tìm kiếm trả về nội dung có sẵn; AI tạo sinh tạo câu trả lời mới nên có thể viết thứ chưa ai viết, và cũng có thể sai.
8. Transformer chỉ là một trong ba yếu tố. Không có dữ liệu khổng lồ và chip đủ mạnh thì không huấn luyện được.
9. Sai vì chỉ một cách chọn là greedy decoding (luôn lấy lựa chọn cao nhất). Phân loại có thể so xác suất với ngưỡng; nhiều mô hình tạo sinh dùng sampling để câu trả lời đa dạng. Câu sửa gợi ý: "AI thường tính xác suất cho các lựa chọn, rồi chọn theo ngưỡng hoặc lấy lựa chọn cao nhất hoặc bốc theo xác suất tùy mục đích." Đáp án sai thường gặp: nói "AI chỉ tính đúng một đáp án".
10. Với ngưỡng 90%: 80% nhỏ hơn 90%, email được giữ lại (không bị đánh dấu thư rác). Với ngưỡng 50%: 80% lớn hơn 50%, email bị đánh dấu thư rác. Cùng mô hình, cùng xác suất, khác ngưỡng thì khác quyết định.
11. (a) cà phê (55%). (b) "trà" được chọn khoảng 30% số lần. Đáp án sai thường gặp: nghĩ sampling vẫn luôn chọn cà phê.
12. Mô hình tạo câu theo mẫu và xác suất phù hợp với dữ liệu đã học, không có bước tự kiểm tra sự thật. Xác suất là ước lượng của mô hình, không phải sự thật. Vì vậy phải kiểm chứng. Đáp án sai thường gặp: "nghe tự tin hoặc xác suất cao nghĩa là đúng".

</details>
