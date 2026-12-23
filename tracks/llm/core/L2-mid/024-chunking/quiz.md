# Quiz: Chia tài liệu

Trả lời mà không mở lại bài.

1. Vì sao không tạo một vector cho cả tài liệu 30 trang?
2. Gối đầu giải quyết vấn đề gì, và tốn gì?
3. `by_chars(text, size=100, overlap=100)` thì sao? Sửa thế nào?
4. Đoạn đúng đứng ở vị trí 1, 4 và không tồn tại cho ba câu hỏi. Tính recall@3 và MRR.
5. Cách A dùng đoạn 1000 ký tự, cách B dùng đoạn 200 ký tự. A có recall@3 cao hơn. Vì sao chưa kết luận được A tốt hơn?
6. Một đoạn chỉ ghi "Thời hạn là 30 ngày". Nó thiếu gì, sửa rẻ nhất bằng cách nào?
7. Số "đứt" bằng 3 nghĩa là gì? Đổi mô hình embedding có giảm được không?
8. Bạn thấy bài viết nói "cỡ đoạn 512 là tốt nhất". Bạn làm gì trước khi dùng con số đó?

<details><summary>Đáp án gợi ý</summary>

1. Một vector trộn mọi ý, và phần vượt giới hạn token bị cắt. Đưa cả tài liệu vào prompt cũng tốn.
2. Câu nằm trên ranh giới vẫn trọn ở một đoạn. Tốn thêm đoạn phải lưu và chữ trùng trong prompt.
3. `ValueError`, bước nhảy bằng 0. `overlap` phải nhỏ hơn `size`.
4. recall@3 = 1/3. MRR = (1 + 0.25 + 0) / 3 ≈ 0.42.
5. 3 đoạn của A đưa vào nhiều chữ gấp nhiều lần. So ở cùng ngân sách.
6. Không biết hạn của việc gì. Gắn tên tài liệu và tên mục vào đầu đoạn.
7. Ba câu trả lời bị cắt đôi. Không: phải đổi cách chia.
8. Đo trên tài liệu và câu hỏi của mình.

</details>
