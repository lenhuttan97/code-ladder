# Quiz: Ollama

Trả lời mà không mở lại bài.

1. Hai lợi ích và hai cái giá của chạy mô hình cục bộ?
2. Lệnh nào cho biết mô hình đang chạy bằng CPU hay GPU?
3. `/api/chat` không gửi `stream` thì trả về dạng gì?
4. Mô hình quên chỉ dẫn ở đầu cuộc trò chuyện dài. Nghi điều gì đầu tiên?
5. Context 256k trên model card có nghĩa là mỗi request được 256k không?
6. Máy sinh 8 token/giây, câu trả lời 400 token mất khoảng bao lâu?
7. `OLLAMA_HOST=0.0.0.0` nguy hiểm ở đâu?
8. Vì sao `except HTTPError` phải đứng trước `except URLError`?

<details><summary>Đáp án gợi ý</summary>

1. Dữ liệu ở lại máy, không trả theo token; cần phần cứng, chậm hơn và có thể kém hơn.
2. `ollama ps`.
3. Nhiều dòng JSON (NDJSON).
4. Đầu vào vượt `num_ctx` và bị cắt.
5. Không. Lúc chạy dùng `num_ctx`, mặc định nhỏ hơn nhiều.
6. Khoảng 50 giây.
7. Ai trong mạng cũng gọi được, không cần mật khẩu.
8. Lớp con phải bắt trước, không thì nhánh đó không bao giờ chạy.

</details>
