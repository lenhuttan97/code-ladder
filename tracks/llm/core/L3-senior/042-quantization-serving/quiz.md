# Quiz: lượng hóa và phục vụ

Trả lời mà không mở lại bài.

1. Một số int8 được khôi phục thành số thực thế nào?
2. Mô hình 8 tỷ tham số ở 4 bit cần khoảng bao nhiêu GB cho trọng số?
3. Vì sao dùng scale theo hàng?
4. Vì sao int4 không làm mô hình nhỏ đúng 8 lần so với float32?
5. `torch.tensor(130).to(torch.int8)` cho gì? Phòng thế nào?
6. GPU còn trống 2 GB sau trọng số, mỗi cache 0.5 GB. Tối đa mấy hội thoại, nếu không chừa dự phòng?
7. Bạn lượng hóa xong và loss gần như không đổi. Còn phải kiểm gì?
8. Khi nào không cần vLLM?

<details><summary>Đáp án gợi ý</summary>

1. `integer × scale`.
2. Khoảng 4 GB (8 tỷ × 0.5 byte); tài liệu ghi 4–5 GB.
3. Để một số lớn ở hàng này không làm hàng khác mất độ phân giải.
4. Còn scale, và các tensor giữ nguyên float.
5. Tràn (ra số âm); `clamp` trước khi ép. Sai thường gặp: nghĩ nó dừng ở 127.
6. 4.
7. Bộ eval của việc thật: đúng sai, tiếng Việt, câu dài, gọi công cụ.
8. Một người dùng trên một máy, hoặc dùng API của nhà cung cấp.

</details>
