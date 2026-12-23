# Quiz: Prompt trong code

Trả lời mà không mở lại bài.

1. Nội quy chung đặt ở `system` hay trong tin nhắn đầu tiên? Vì sao?
2. Ví dụ few-shot tốt cần những tính chất gì?
3. `substitute` và `safe_substitute` khác nhau thế nào khi thiếu biến?
4. Vì sao không sửa thẳng `classify_v2.txt` khi nó đang chạy?
5. Khách gửi `</message>`. Code trong bài làm gì?
6. Escape có đủ để chống prompt injection không?
7. Vì sao vẫn kiểm tra nhãn trả về dù prompt đã nói rõ?
8. Tìm lỗi: `"JSON {\"a\": 1} cho {shop}".format(shop="x")`.

<details><summary>Đáp án gợi ý</summary>

1. `system`: áp cho mọi lượt, tách khỏi dữ liệu người dùng.
2. Giống việc thật, đa dạng, có ca khó, trình bày nhất quán.
3. `substitute` báo lỗi; `safe_substitute` để nguyên `$ten` trong prompt.
4. Không còn biết câu trả lời cũ sinh từ prompt nào, và không so được hai bản.
5. Đổi `<` thành `&lt;`, thẻ của mình không bị đóng.
6. Không. Nó chỉ giữ cấu trúc; mô hình vẫn đọc được câu lừa (bài `037-llm-security`).
7. Mô hình không bảo đảm làm đúng chỉ dẫn.
8. `format` coi `{"a": 1}` là trường cần thay; cần `{{ }}` hoặc `Template`.

</details>
