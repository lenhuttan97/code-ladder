# Quiz: Đánh giá tự động

Trả lời mà không mở lại bài.

1. Khi nào chấm bằng code không đủ?
2. Kappa bằng 0 nghĩa là gì?
3. Người chấm cho 18 pass, 2 fail. Bộ chấm luôn trả pass. Tỉ lệ khớp và kappa là bao nhiêu?
4. Bộ chấm dùng để chặn câu trả lời sai. `pass_sai` hay `fail_sai` nguy hiểm hơn?
5. Mô hình chấm trả "Câu này ổn". Code nên làm gì?
6. Vì sao nên bắt người chấm liệt kê từng ý trước khi ra phán quyết, và làm sao biết nó có giúp không?
7. Lời dặn mới tăng tỉ lệ khớp từ 0.70 lên 0.75 nhưng làm hỏng 3 ca. Bạn xem gì?
8. Vì sao nên giữ một phần ca không dùng khi chỉnh lời dặn?

<details><summary>Đáp án gợi ý</summary>

1. Khi nhiều cách viết đều đúng và không so chuỗi được.
2. Không hơn may rủi theo tỉ lệ nhãn. Sai hay gặp: "không khớp ca nào".
3. 0.90 và 0.
4. `pass_sai`: câu sai lọt tới người dùng.
5. Ghi là không đọc được, đếm riêng, chuyển người; không tự đoán.
6. Buộc nó đối chiếu trước khi kết luận; đo với nhãn người, so với bản không liệt kê.
7. Ba ca bị hỏng là loại gì; nếu là lỗi nghiêm trọng thì không nhận.
8. Để con số cuối không bị tối ưu theo chính những ca đó.

</details>
