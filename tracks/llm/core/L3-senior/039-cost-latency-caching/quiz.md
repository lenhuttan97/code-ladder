# Quiz: Chi phí và độ trễ

Trả lời mà không mở lại bài.

1. Ba phần của prompt được xử lý theo thứ tự nào?
2. Vì sao giờ hiện tại đặt đầu `system` làm hỏng cache?
3. Làm sao biết một yêu cầu đã đọc cache?
4. Prefix 300 token có `cache_control` thì sao?
5. Ghi cache 5 phút đắt hơn gửi thường bao nhiêu lần?
6. Batch giảm giá bao nhiêu, hạn xử lý bao lâu?
7. Vì sao phải ghép kết quả batch theo `custom_id`?
8. Việc nào không nên đưa vào batch?

<details><summary>Đáp án gợi ý</summary>

1. `tools`, `system`, `messages`.
2. Tiền tố đổi mỗi lần nên không khớp entry cũ.
3. `cache_read_input_tokens` lớn hơn 0.
4. Không cache, không báo lỗi.
5. 1,25 lần.
6. 50%; tối đa 24 giờ.
7. Thứ tự trả về không được bảo đảm.
8. Việc người dùng đang chờ trả lời.

</details>
