# Quiz: Vì sao AI bịa

1. Kể bốn giới hạn của LLM, mỗi giới hạn một câu bằng lời của bạn.
2. Dùng vòng lặp đoán token, giải thích vì sao mô hình có thể đưa ra một trích dẫn trông rất thật cho bài báo không tồn tại.
3. Hallucination có hai kiểu. Cho mỗi kiểu một ví dụ không có trong bài.
4. Vì sao một chi tiết sai ở câu đầu dễ kéo theo nhiều câu sai phía sau?
5. **Điền vào chỗ trống.** Cửa sổ ngữ cảnh gồm lịch sử trò chuyện, ____ và cả ____. Khi ngữ cảnh rất dài, thông tin nằm ở ____ dễ bị dùng kém nhất.
6. Bạn cần con số chính xác từ một phép tính 12 bước. Nêu hai cách để không phải tin vào phép tính nhẩm của AI.
7. **Phân loại và xử lý.** (a) Đường dẫn bài báo bấm vào không có. (b) Lãi kép 5 năm tính ra lệch với máy tính. (c) Trả lời theo quy định cũ dù đã có quy định mới. (d) Quên yêu cầu nêu từ đầu cuộc trò chuyện dài.
8. **Tìm lỗi trong cách nghĩ.** "Tôi bảo nó kiểm tra lại, nó đổi đáp án, vậy đáp án mới chắc đúng." Sai ở đâu?
9. **Tìm lỗi trong cách nghĩ.** "AI bịa nguồn, tức là nó cố ý lừa mình." Bạn giải thích lại thế nào?
10. Bạn bật tìm web rồi hỏi tin tức sáng nay. Giới hạn nào được giảm bớt? Giới hạn nào vẫn còn?

<details>
<summary>Đáp án gợi ý</summary>

1. Mốc kiến thức: không biết chuyện sau ngày dừng dữ liệu. Hallucination: viết điều sai nghe hợp lý. Cửa sổ ngữ cảnh: chỉ xét được lượng chữ có hạn mỗi lần. Toán và suy luận: dễ trượt ở phép tính nhiều bước.
2. Nó chọn token hợp với đoạn đang viết, không có bước kiểm tra sự thật. Trích dẫn có khuôn quen (tên, năm, tạp chí), nên nó điền khuôn bằng các mẩu nghe hợp lý.
3. Sai so với thực tế: gán nhầm tác giả cho một bài hát. Sai so với tài liệu được đưa: tóm tắt biên bản họp mà thêm một quyết định không ai nêu. Sai thường gặp: chỉ nhớ kiểu thứ nhất.
4. Token đã viết trở thành đầu vào cho lần đoán sau, nên các câu sau được viết cho khớp với chỗ sai.
5. tài liệu bạn đưa vào; câu trả lời đang viết; giữa.
6. Hai trong các cách: bật chức năng chạy code; nhờ nêu công thức rồi tự tính bằng bảng tính hoặc máy tính; tính lại từng bước độc lập.
7. (a) Hallucination: tìm tên bài ở nguồn ngoài, không thấy thì bỏ. (b) Toán: dùng máy tính hoặc bảng tính. (c) Mốc kiến thức: tìm web hoặc dán quy định mới. (d) Cửa sổ ngữ cảnh: nhắc lại yêu cầu hoặc mở cuộc trò chuyện mới.
8. Hỏi lại chỉ chạy lại vòng lặp, không thêm bằng chứng. Đáp án có thể đổi từ đúng sang sai. Cần nguồn ngoài.
9. Mô hình không biết câu đó sai. Nó viết tiếp theo khuôn quen khi thiếu thông tin. Vì vậy cách chữa là đưa thông tin và kiểm chứng.
10. Giảm vấn đề mốc kiến thức. Hallucination vẫn còn: nó có thể đọc nhầm trang hoặc tóm tắt sai, nên vẫn phải mở nguồn.

</details>
