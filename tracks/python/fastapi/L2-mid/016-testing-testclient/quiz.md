# Quiz: Test API

Trả lời mà không mở lại bài.

1. `TestClient` có mở cổng mạng không? Nó đi qua những phần nào của ứng dụng?
2. Kể năm loại trường hợp cần test cho `DELETE /orders/{id}`.
3. Viết test tải lên một file 3 byte tên `a.txt`.
4. Làm sao kiểm tra email được gửi đúng một lần mà không gửi thật?
5. `raise_server_exceptions=False` dùng khi nào?
6. Test "chưa đăng nhập thì 401" lại nhận 200 khi chạy cả bộ. Nghi ngờ gì?
7. Test chỉ có `assert response.status_code == 201` sau khi tạo đơn. Bổ sung hai kiểm tra.
8. Vì sao liệt kê hết đường dẫn trong một test lại có ích cho bảo mật?

<details><summary>Đáp án gợi ý</summary>

1. Không. Định tuyến, middleware, dependency, kiểm tra dữ liệu, endpoint, đổi sang JSON.
2. Xóa được; không tồn tại; chưa đăng nhập; đơn của người khác; xóa xong thì đọc lại không còn.
3. `client.post("/files", files={"file": ("a.txt", b"abc")})`.
4. Override dependency bằng đối tượng ghi lại các lần gọi, rồi so danh sách.
5. Khi muốn kiểm tra phản hồi 500 mà khách nhận được.
6. Cookie hoặc `dependency_overrides` còn sót từ test trước.
7. Thân phản hồi đúng dữ liệu; `GET` lại thấy đơn vừa tạo.
8. Ai thêm đường dẫn mới cũng phải sửa test, nên không thể quên hỏi "có cần đăng nhập không?".

</details>
