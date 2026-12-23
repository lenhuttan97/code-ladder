# Quiz: định tuyến

Trả lời mà không mở lại bài.

1. Route gồm những gì?
2. `/users/:id` với URL `/users/7`: `req.params.id` kiểu gì?
3. Lấy `?sort=name` ở đâu?
4. Hai route `/:page` và `/help` khai theo thứ tự đó. `GET /help` vào đâu?
5. Viết đường dẫn khớp `/files` và `/files/a`.
6. `/*` trong Express 5 gây chuyện gì?
7. `PUT` vào đường dẫn chỉ có `get` trả mã nào?
8. Vì sao `return` sau `res.status(404).send(...)`?

<details><summary>Đáp án gợi ý</summary>

1. Method, đường dẫn, hàm xử lý.
2. Chuỗi `"7"`. Sai thường gặp: số.
3. `req.query.sort`.
4. `/:page`, vì đứng trước.
5. `/files{/:name}`.
6. Lỗi ngay khi đăng ký.
7. 404 theo mặc định.
8. Để không chạy tiếp và gửi lần hai.

</details>
