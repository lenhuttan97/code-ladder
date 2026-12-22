# Quiz: Server bằng http

1. Hàm đưa vào `createServer` được gọi khi nào, với hai tham số gì?
2. Vì sao đọc nội dung `POST` phải dùng `for await`?
3. Vì sao phải giới hạn kích thước nội dung?
4. Chọn mã: (a) thiếu trường bắt buộc; (b) `DELETE` trên đường dẫn chỉ có `GET`; (c) lỗi gõ sai trong code; (d) tạo thành công.
5. Vì sao response 500 không kèm `error.stack`?
6. `listen(0)` nghĩa là gì? Dùng lúc nào?
7. **Tìm lỗi.** `ERR_HTTP_HEADERS_SENT` xuất hiện ở nhánh kiểm tra dữ liệu. Thiếu gì?
8. **Tìm lỗi.** `if (request.url === "/tasks")` không khớp khi gọi `/tasks?done=1`. Sửa.
9. **Tìm lỗi.** Một request gây lỗi trong hàm `async` làm cả server dừng. Vì sao?
10. Express làm hộ những việc nào trong `app.js`?

<details>
<summary>Đáp án gợi ý</summary>

1. Mỗi khi có request; `request` và `response`.
2. Nội dung là stream, đến từng mảnh.
3. Kẻ xấu gửi rất nhiều dữ liệu có thể làm đầy bộ nhớ.
4. (a) 400; (b) 405; (c) 500; (d) 201.
5. Lộ đường dẫn và cấu trúc hệ thống; ghi vào nhật ký là đủ.
6. Hệ điều hành chọn cổng trống; dùng khi kiểm thử.
7. `return` sau khi đã trả lời.
8. So `new URL(request.url, "http://localhost").pathname`.
9. Promise bị từ chối mà không ai bắt. Bọc `try`/`catch` quanh toàn bộ xử lý.
10. Định tuyến, đọc JSON có giới hạn, `res.json`, gom lỗi vào một chỗ.

</details>
