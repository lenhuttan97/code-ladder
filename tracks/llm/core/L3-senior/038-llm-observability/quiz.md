# Quiz: Giám sát hệ thống LLM

Trả lời mà không mở lại bài.

1. Trace khác span thế nào?
2. `gen_ai.usage.input_tokens` gồm những gì?
3. Vì sao p95 hữu ích hơn trung bình?
4. Tỉ lệ bị chê chia cho số nào?
5. Vì sao mặc định không ghi nội dung prompt?
6. Regex che được gì, bỏ sót gì?
7. Model không có trong bảng giá thì code nên làm gì?
8. Log production giúp bộ đánh giá ra sao?

<details><summary>Đáp án gợi ý</summary>

1. Trace là cả yêu cầu; span là một bước, có cha con.
2. Token mới, token đọc cache và token ghi cache.
3. Trung bình che mất nhóm chậm.
4. Số lượt có phản hồi, không phải tổng số lượt.
5. Có dữ liệu cá nhân; ghi ra là thêm một chỗ có thể lộ.
6. Được email, số điện thoại; sót tên, địa chỉ.
7. Dừng báo lỗi, không tính là 0.
8. Lượt lỗi, bị chê thành ca kiểm tra mới.

</details>
