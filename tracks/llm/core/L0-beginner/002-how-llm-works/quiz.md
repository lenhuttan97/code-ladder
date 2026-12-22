# Quiz: LLM hoạt động thế nào

Câu 9–11 dựa vào phần Python tùy chọn; bỏ qua được nếu bạn chưa học lập trình.

1. Token là gì? Cho một ví dụ một từ bị cắt thành nhiều token.
2. Không nhìn lại bài, kể bốn bước của vòng lặp mà LLM dùng để viết một câu.
3. Đoạn đang có là "Mẹ nấu ___" và mô hình cho: cơm 60%, phở 25%, canh 15%. Nó chọn "phở". Chuyện gì xảy ra ngay sau đó, và bảng xác suất kế tiếp có giống bảng này không?
4. Bạn hỏi cùng một câu hai lần và nhận hai câu trả lời khác nhau. Có phải ứng dụng bị lỗi không? Giải thích.
5. Bạn cần mười cái tên khác nhau cho một quán cà phê. Bạn muốn temperature thấp hay cao? Vì sao?
6. Kể ba giai đoạn của một LLM. Ở giai đoạn nào tham số của mô hình thay đổi, ở giai đoạn nào thì không?
7. **Tìm lỗi trong cách nghĩ.** "Hôm qua tôi đã chỉ cho chatbot chỗ sai, nên từ nay ai hỏi nó cũng trả lời đúng." Sai ở đâu?
8. **Tìm lỗi trong cách nghĩ.** "Đặt temperature thật thấp là hết nói sai." Sai ở đâu?
9. **Đoán output.** Với dữ liệu trong `next_word.py`, `predict("học")` in ra gì? Giải thích bằng số lần đếm.
10. **Tìm và sửa lỗi.** `counts["xin"].most_common(1)` với `counts = {"tôi": Counter({"thích": 3})}` báo lỗi gì? Sửa thế nào?
11. Gặp từ chưa từng thấy, `predict` trả về `None`. LLM thật thường làm gì trong tình huống tương tự? Điều đó nguy hiểm ở chỗ nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Mẩu chữ nhỏ nhất mà mô hình xử lý: cả từ, mảnh từ hoặc ký tự. Ví dụ `unwatched` thành `un`, `watch`, `ed`. Sai thường gặp: "token là từ".
2. Đọc các token đang có; tính xác suất cho token kế tiếp; chọn một token; gắn vào cuối rồi lặp lại, tới khi gặp token báo hết hoặc chạm giới hạn độ dài.
3. "phở" được gắn vào, đoạn thành "Mẹ nấu phở", rồi mô hình tính lại từ đầu với đoạn mới. Bảng kế tiếp khác vì ngữ cảnh đã khác. Sai thường gặp: nghĩ mô hình đã soạn sẵn cả câu.
4. Không. Mô hình thường bốc token theo xác suất, nên mỗi lần có thể đi một hướng khác.
5. Cao, vì cần đa dạng. Temperature thấp sẽ cho những cái tên giống nhau. Bạn vẫn phải tự chọn lọc.
6. Pretraining và fine-tuning có chỉnh tham số. Deployment thì không: mô hình chỉ dùng tham số đã có để trả lời.
7. Tham số không đổi khi trò chuyện. Lời sửa chỉ nằm trong cuộc trò chuyện của bạn, người khác không nhận được.
8. Temperature thấp chỉ làm câu trả lời ổn định. Nếu lựa chọn có xác suất cao nhất là sai thì nó sẽ sai đều đặn.
9. `lập`: sau "học" có "lập" hai lần và "tiếng" một lần.
10. `KeyError: 'xin'` vì khóa "xin" không có trong từ điển. Kiểm tra `if "xin" in counts` trước, hoặc dùng `counts.get("xin")`.
11. Nó vẫn chọn một token nghe hợp lý và viết tiếp. Nguy hiểm vì người đọc không thấy dấu hiệu nào cho biết mô hình đang thiếu thông tin.

</details>
