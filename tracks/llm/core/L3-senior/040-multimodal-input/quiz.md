# Quiz: ảnh và tài liệu

Trả lời mà không mở lại bài.

1. Khối nào dùng cho ảnh, khối nào cho PDF?
2. Ảnh 560×280 px tốn bao nhiêu token?
3. Vì sao trường `total` nên cho phép `null`?
4. Tổng các món khớp với tổng cộng. Đã đủ để duyệt tự động chưa? Vì sao?
5. File ảnh 9 MB có gửi được không, với giới hạn 10 MB sau base64?
6. Tìm lỗi: `"data": base64.standard_b64encode(image)`.
7. Vì sao PDF tốn token hơn chính đoạn chữ trong nó?
8. Lấy chữ từ câu trả lời thế nào cho an toàn?

<details><summary>Đáp án gợi ý</summary>

1. `image` và `document`.
2. `20 × 10 = 200`.
3. Không đọc được thì để trống, tránh mô hình bịa số.
4. Chưa: hai lỗi có thể bù nhau, và việc rủi ro cao cần người.
5. Không: thành khoảng 12 MB. Sai thường gặp: so 9 với 10.
6. Thiếu `.decode()`; đang là `bytes`.
7. Mỗi trang còn được gửi dưới dạng ảnh.
8. Nối `block.text` của mọi khối có `type == "text"`, sau khi kiểm `stop_reason`.

</details>
