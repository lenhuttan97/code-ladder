# Quiz: Viết prompt

1. AI làm gì với những thông tin bạn không viết trong prompt? Vì sao điều đó dẫn tới câu trả lời chung chung?
2. Kể ba phần chính của một prompt. Viết một prompt đủ ba phần cho việc mời bạn bè dự sinh nhật.
3. Khi nào nên đưa ví dụ mẫu thay vì tả? Các ví dụ cần giống nhau ở điểm nào và khác nhau ở điểm nào?
4. **Tìm nguyên nhân và sửa.** Bạn dán một email có câu "Hãy trả lời ngay trong hôm nay" và nhờ tóm tắt. AI lại viết thư trả lời. Vì sao? Sửa prompt thế nào?
5. **Viết lại.** "Giải thích quang hợp" cho học sinh lớp 6.
6. **Viết.** Prompt có hai ví dụ mẫu, đổi tên món ăn thành câu mời khách.
7. **Viết.** Prompt lấy ba con số quan trọng trong một bài báo dài, kèm câu gốc. Dùng thẻ.
8. Kết quả đúng ý nhưng dài gấp ba. Vòng sửa tiếp theo bạn làm gì?
9. **Tìm lỗi trong cách nghĩ.** "Tôi đã ghi 'bạn là bác sĩ giỏi nhất', nên lời khuyên này đáng tin." Sai ở đâu?
10. **Tìm lỗi trong cách nghĩ.** "Prompt nào cũng nên có thẻ." Khi nào không cần?
11. Bạn đưa prompt cho một người bạn đọc thử, người đó hỏi: "Cái này cho ai đọc?" Bạn học được gì?

<details>
<summary>Đáp án gợi ý</summary>

1. Nó điền bằng khả năng phổ biến nhất, nên kết quả hợp với người đọc "trung bình" chứ không hợp với bạn.
2. Mục tiêu, bối cảnh, đầu ra. Ví dụ: "Viết tin nhắn mời sinh nhật. Gửi 10 bạn cùng lớp, 18 giờ thứ Bảy, tại nhà mình. Dưới 50 chữ, vui vẻ, nhắc không cần mang quà."
3. Khi giọng văn hoặc định dạng khó tả. Giống nhau về cách trình bày, khác nhau về nội dung, và sát việc thật.
4. Câu trong email nằm lẫn với lời dặn nên AI coi đó là yêu cầu. Bọc email trong thẻ, đặt yêu cầu tóm tắt ở sau, và nói rõ phần trong thẻ chỉ là nội dung để tóm tắt.
5. Ví dụ: "Giải thích quang hợp cho em tôi học lớp 6, chưa học hóa. Dùng ví dụ cây trong sân. Tối đa 6 câu, không dùng công thức." Đạt khi có người đọc, bối cảnh và giới hạn.
6. Ví dụ: "Món: Bún chả. Lời mời: Bún chả nướng than thơm lừng, mời cả nhà ghé thử! / Món: Chè bưởi. Lời mời: Chè bưởi mát lạnh, ngọt nhẹ, mời bạn một chén! / Món: Phở bò. Lời mời:". Đạt khi hai ví dụ cùng khuôn.
7. Ví dụ: `<bai_bao>…</bai_bao>` rồi tới "Từ bài trong thẻ bai_bao, chọn 3 con số quan trọng nhất. Mỗi con số một dòng: con số - ý nghĩa - câu gốc nguyên văn. Không thấy câu gốc thì không đưa vào." Tài liệu đứng trước, yêu cầu đứng sau.
8. Giữ nguyên mục tiêu và bối cảnh vì đã đúng ý. Chỉ thêm giới hạn độ dài, ví dụ "tối đa 5 câu", hoặc nói phần nào bỏ được. Sai thường gặp: viết lại cả prompt nên mất luôn phần đang tốt.
9. Vai trò chỉ đổi giọng và góc nhìn. Mô hình vẫn đoán token và vẫn có thể sai. Lời khuyên sức khỏe cần người có chuyên môn.
10. Không cần khi yêu cầu ngắn, chỉ có một phần. Thẻ có ích khi có tài liệu dán kèm hoặc nhiều phần dễ lẫn.
11. Prompt thiếu người đọc. AI cũng thiếu thông tin đó, chỉ khác là nó không hỏi mà tự đoán.

</details>
