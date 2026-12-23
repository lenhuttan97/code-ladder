# Quiz: Context engineering

Trả lời mà không mở lại bài.

1. Vì sao không cứ dùng cửa sổ 1 triệu token mà nhồi hết vào?
2. Kể bốn cách quản lý context và một cái giá của mỗi cách.
3. Vì sao thử xóa kết quả công cụ cũ trước khi tóm tắt cả lịch sử?
4. Bỏ tin `assistant` chứa `tool_use` mà giữ `tool_result` thì sao?
5. Agent con có làm giảm tổng số token không? Nó giúp gì?
6. Tên ghi chú do mô hình chọn: kiểm tra gì?
7. Context editing phía server khác tự cắt ở client ở điểm nào?
8. Làm sao biết bản tóm tắt đã làm mất điều cần thiết?

<details><summary>Đáp án gợi ý</summary>

1. Tốn tiền, chậm, và độ chính xác giảm khi context dài.
2. Chọn (thêm bước), nén (mất chi tiết), tách (thêm request), lưu (phải ghi đúng điều).
3. Mất ít thông tin hơn, và có thể đọc lại.
4. Lịch sử không hợp lệ, API từ chối.
5. Không nhất thiết; nó giữ context của agent chính gọn và tập trung.
6. Đường dẫn đã chuẩn hóa phải nằm ngay trong thư mục ghi chú.
7. Client giữ nguyên lịch sử, server lọc trước khi mô hình đọc; khối thinking không bị hỏng.
8. Ca kiểm tra hỏi đúng chi tiết đó sau khi nén.

</details>
