# Quiz: LLM hoạt động thế nào

1. LLM học bằng cách làm việc gì? Nói bằng lời của bạn.
2. Kể ba giai đoạn của một LLM và việc chính của mỗi giai đoạn.
3. Điền vào chỗ trống: Kiến thức của mô hình chủ yếu đến từ giai đoạn ____. Giai đoạn ____ dạy nó làm theo chỉ dẫn và hữu ích hơn.
4. Temperature thấp và temperature cao khác nhau ở điểm nào? Chọn mức nào khi cần câu trả lời ổn định?
5. **Đoán output.** Với dữ liệu trong `next_word.py`, `predict("học")` in ra gì? Giải thích bằng số lần đếm.
6. **Đoán output.** `predict("xin")` in ra gì, và vì sao chương trình không báo lỗi?
7. **Tìm lỗi.** Đoạn `counts["xin"].most_common(1)` với `counts = {"tôi": Counter({"thích": 3})}` báo lỗi gì? Sửa thế nào?
8. Vì sao bản đếm trong bài không phải là LLM thật? Nêu hai điểm khác.
9. Một bạn nói: "Tôi sửa lỗi cho chatbot hôm qua, nên hôm nay nó nhớ và giỏi hơn." Câu này có đúng không? Giải thích.
10. Một bạn nói: "Chatbot tra câu trả lời trong kho rồi đọc lên." Sửa lại cho đúng.

<details>
<summary>Đáp án gợi ý</summary>

1. Đoán chữ kế tiếp dựa trên các chữ đã có, lặp lại để viết cả đoạn.
2. Huấn luyện trước: đọc hàng tỷ ví dụ và học đoán chữ kế tiếp. Tinh chỉnh: học làm theo chỉ dẫn, hữu ích, tránh nội dung có hại. Triển khai: nhận prompt của người dùng và sinh câu trả lời.
3. huấn luyện trước (pretraining); tinh chỉnh (fine-tuning).
4. Temperature thấp: chọn lựa chọn khả năng cao nhất, ổn định, dễ đoán. Temperature cao: ngẫu nhiên hơn, đa dạng hơn nhưng dễ lạc đề. Cần ổn định thì chọn thấp.
5. `lập`, vì sau "học" có "lập" hai lần (trong "học lập trình" ở hai câu) và "tiếng" một lần.
6. `None`: hàm `predict` kiểm tra từ chưa có trong dữ liệu thì trả về `None`, không đoán và không báo lỗi. Đáp án sai thường gặp: nghĩ sẽ báo lỗi hoặc đoán đại một từ.
7. `KeyError: 'xin'`, vì "xin" chưa có trong dữ liệu. Sửa bằng cách kiểm tra `if word in counts` trước khi dùng.
8. Hai điểm trong: chỉ nhìn một từ phía trước; chỉ đếm vài câu, không học từ hàng tỷ ví dụ; không có tham số học được; không hiểu ngữ cảnh dài.
9. Không đúng. Kiến thức đến từ huấn luyện đã xong; trong cuộc trò chuyện nó chỉ dùng những gì bạn đưa vào cuộc trò chuyện đó. Đáp án sai thường gặp: "nó nhớ mãi".
10. Nó tạo câu mới từng bước bằng cách đoán chữ kế tiếp, không lấy câu có sẵn từ kho, nên cùng câu hỏi có thể ra câu trả lời hơi khác.

</details>
