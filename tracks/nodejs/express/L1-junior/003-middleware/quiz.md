# Quiz: middleware

Trả lời mà không mở lại bài.

1. Ba tham số của middleware?
2. Hai cách kết thúc hợp lệ?
3. Quên cả hai thì khách thấy gì?
4. `app.use(log)` đặt sau `app.get("/")`. `log` có chạy khi GET `/`?
5. Trong router gắn ở `/admin`, `req.path` của `/admin/users`?
6. Vì sao `count(name)` trả về một hàm?
7. `app.use(express.json)` sai chỗ nào?
8. Sau `res.status(401)...` trong middleware, làm gì?

<details><summary>Đáp án gợi ý</summary>

1. `req`, `res`, `next`.
2. Trả lời, hoặc `next()`.
3. Treo tới khi hết hạn.
4. Không, route đã trả lời.
5. `/users`; `req.baseUrl` là `/admin`.
6. Để mỗi route nhận tham số riêng.
7. Phải gọi `express.json()`.
8. `return`, không gọi `next()`.

</details>
