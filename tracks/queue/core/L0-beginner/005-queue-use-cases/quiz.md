# Quiz: Dùng hàng đợi khi nào

1. Không nhìn bài, viết lại bốn câu hỏi. Câu nào nên hỏi đầu tiên, vì sao?
2. Kể ba loại việc hợp với hàng đợi và điểm chung của chúng.
3. Vì sao thu nhỏ ảnh chia cho nhiều worker dễ hơn xử lý các bước của cùng một đơn hàng?
4. Khi nào một bảng trong cơ sở dữ liệu là đủ làm hàng đợi?
5. **Quyết định.** (a) Gửi 3000 giấy báo điểm PDF trong một buổi sáng. (b) Kiểm tra mã giảm giá khi khách gõ. (c) Mỗi 2 giờ sáng xóa file tạm. (d) 20 người dùng, mỗi tuần một email nhắc.
6. **Tìm lỗi trong cách nghĩ.** "Trang tìm kiếm mất 5 giây, đưa vào hàng đợi là xong."
7. **Tìm lỗi trong cách nghĩ.** "Trừ tiền đưa vào hàng đợi như gửi email là được." Còn thiếu điều gì?
8. Vì sao nên lưu ảnh gốc xong mới báo "đã tải lên", còn ảnh thu nhỏ thì làm sau được?
9. Bạn của bạn muốn dùng Kafka cho trang bán hàng có 10 đơn mỗi ngày. Bạn hỏi lại câu gì?

<details>
<summary>Đáp án gợi ý</summary>

1. Người dùng có cần kết quả ngay không; việc có chậm hoặc dồn dập không; trễ được không; làm hai lần thì sao. Câu đầu loại được nhiều trường hợp nhất.
2. Gửi thông báo, xử lý file nặng, tổng hợp báo cáo. Chậm, trễ được, làm lại được.
3. Mỗi ảnh độc lập. Các bước của một đơn phải đúng thứ tự, nhiều worker cùng làm thì dễ đảo.
4. Khi lượng việc ít, đã có sẵn cơ sở dữ liệu và chỉ vài chương trình dùng chung.
5. (a) Hàng đợi: chậm, dồn dập, trễ vài phút được; cần chống gửi trùng. (b) Không: cần ngay, gọi thẳng. (c) Không cần hàng đợi: lịch chạy là đủ. (d) Không: quá ít, một lịch chạy hằng tuần gửi thẳng. Sai thường gặp: thấy "email" là chọn hàng đợi.
6. Người dùng cần kết quả nên vẫn chờ. Phải tìm chỗ chậm, ví dụ câu SQL.
7. Chống trùng, vì tin có thể được xử lý lại; và trang phải hiện "đang xử lý" thay vì "đã trả".
8. Ảnh gốc mất thì không làm lại được. Ảnh nhỏ thì tạo lại từ ảnh gốc lúc nào cũng được.
9. Ví dụ: "Việc nào đang chậm hoặc bị mất? Gọi thẳng thì hỏng ở đâu?" Đạt khi câu hỏi nhắm vào vấn đề thật, không nhắm vào công cụ.

</details>
