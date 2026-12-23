# Quiz: An toàn LLM

Trả lời mà không mở lại bài.

1. Injection gián tiếp đến từ đâu?
2. Vì sao mô hình không phân biệt chắc được lệnh và dữ liệu?
3. Agent tóm tắt email có cần `send_email` không? Vì sao quan trọng?
4. Cảnh báo trong `system` đã đủ chưa? Dẫn kết quả trong bài.
5. Vì sao so `address.endswith("example.com")` là lỗi?
6. Ảnh markdown trong câu trả lời rò dữ liệu kiểu nào?
7. Người duyệt cần thấy gì trước khi đồng ý?
8. Cổng mặc định nên cho hay chặn khi thiếu thông tin?

<details><summary>Đáp án gợi ý</summary>

1. Nội dung bên thứ ba mà mô hình đọc: web, email, file, kết quả công cụ.
2. Cả hai đều là chữ trong cùng một context.
3. Không. Không có quyền thì bị lừa cũng không gửi được.
4. Không: 9/10 lượt vẫn đòi gửi.
5. `evil-example.com` hay `a@xexample.com` cũng khớp.
6. Giao diện tải ảnh từ URL lạ, dữ liệu nằm trong tham số URL.
7. Đúng tên công cụ và đủ tham số sẽ chạy.
8. Chặn.

</details>
