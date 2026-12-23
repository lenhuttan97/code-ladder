# Quiz: file tĩnh và template

Trả lời mà không mở lại bài.

1. File `public/img/a.png` có URL nào?
2. `express.static` không thấy file thì sao?
3. Vì sao dùng `import.meta.dirname`?
4. Gắn thư mục dưới `/assets` thế nào?
5. `GET /.env` trong thư mục tĩnh trả gì theo mặc định?
6. 304 nghĩa là gì?
7. Chèn tên người dùng vào HTML cần gì?
8. Vì sao không để file tải lên trong `public`?

<details><summary>Đáp án gợi ý</summary>

1. `/img/a.png`. Sai thường gặp: `/public/img/a.png`.
2. Gọi `next()`.
3. Đường dẫn không đổi theo thư mục chạy.
4. `app.use("/assets", express.static(dir))`.
5. 404.
6. Bản đã lưu còn đúng.
7. Escape.
8. Có thể bị phục vụ như trang thật của bạn.

</details>
