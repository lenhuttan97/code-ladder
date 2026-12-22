# Quiz: Mini-project server file tĩnh

1. Path traversal là gì? Cho một địa chỉ tấn công.
2. Vì sao kiểm tra sau khi `resolve`, không tìm chuỗi `..` trong địa chỉ?
3. Vì sao so với `root + sep` chứ không phải chỉ `root`?
4. `Content-Type` sai gây ra chuyện gì với file CSS?
5. Vì sao dùng `pipeline` thay vì `readFile` rồi `end`?
6. Địa chỉ xấu trả 404 thay vì 403. Lợi ích?
7. 304 nghĩa là gì? Header nào giúp server quyết định?
8. **Tìm lỗi.** Bài kiểm tra bằng `fetch("/../package.json")` báo an toàn, nhưng server vẫn bị khai thác. Vì sao?
9. **Tìm lỗi.** Server dừng khi người dùng đóng trang trong lúc tải file lớn. Thiếu gì?
10. Yêu cầu `HEAD` khác `GET` thế nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Dùng `..` để đọc file ngoài thư mục cho phép: `/..%2f.env`.
2. Có nhiều cách mã hóa; kiểm tra kết quả cuối cùng thì không cách nào lọt.
3. `public-secret` cũng bắt đầu bằng `public`.
4. Trình duyệt bỏ qua, trang mất kiểu dáng.
5. Bộ nhớ không tăng theo kích thước file, và nội dung tới người xem sớm hơn.
6. Không tiết lộ file nào tồn tại.
7. Bản trong bộ nhớ đệm vẫn đúng. `If-None-Match` so với `ETag`.
8. `fetch` rút gọn `..` trước khi gửi. Dùng `http.request` hoặc `curl --path-as-is`.
9. Bắt lỗi của `pipeline`.
10. Chỉ trả header, không có nội dung.

</details>
