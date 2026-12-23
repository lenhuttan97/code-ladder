title: Server đầu tiên và định tuyến
+ https://expressjs.com/en/starter/hello-world.html  # server nhỏ nhất (Express 5)
+ https://expressjs.com/en/guide/routing.html  # route theo method, tham số đường dẫn, app.route
+ https://expressjs.com/en/guide/migrating-5.html  # cú pháp đường dẫn mới: *splat, {/:name}

# Mục tiêu

Sau bài này, người học làm được:

1. Cài Express và chạy một server.
2. Viết route theo method và đường dẫn.
3. Đọc tham số trong đường dẫn và query string.
4. Tránh lỗi thứ tự route và cú pháp đường dẫn cũ.

# Giải thích

`nodejs/core#010` dựng server bằng module `http`: tự so `req.url`, tự đặt header. **Express** là thư viện mỏng bọc việc đó.

## 1. Cài đặt

```bash
npm init -y
npm install express@5.3.0
```

Thêm `"type": "module"` vào `package.json` để dùng `import`. Bài dùng Express 5.3.0 trên Node 24.

## 2. Route

**Route** là cặp (method, đường dẫn) gắn với một hàm xử lý:

```js
app.get("/books/:id", (req, res) => { ... });
```

`app.get`, `app.post`, `app.delete`... tương ứng method. `:id` là **tham số đường dẫn**, nằm trong `req.params.id`. Phần sau dấu `?` nằm trong `req.query`. Cả hai đều là **chuỗi**.

Express xét route theo **thứ tự khai báo** và dừng ở cái đầu tiên khớp. Không route nào khớp thì trả 404.

## 3. Cú pháp đường dẫn của Express 5

| Muốn | Viết |
|---|---|
| đoạn tùy chọn | `/greet{/:name}` |
| phần còn lại | `/docs/*path` (giá trị là mảng) |

Dấu `*` trần và `?` của Express 4 không còn dùng được.

# Ví dụ

Chạy `npm install` rồi `bash code/run.sh`. Để ví dụ tự kết thúc, mỗi file gọi chính server của nó qua `serve.js` rồi đóng lại:

@@code serve.js

Trong ứng dụng thật, bạn viết `app.listen(3000)` và để nó chạy.

## Ví dụ mẫu (I Do): danh sách sách

@@code app.js

@@out app.txt

- `/books?author=B` và `/books` dùng chung một route; query chỉ lọc.
- `req.params.id` là chuỗi `"1"`, phải đổi bằng `Number` trước khi so.
- `return` sau khi trả 404 để không chạy tiếp.
- `POST /books` chưa khai báo nên nhận 404.

## Cùng làm (We Do): cộng hai số

File đầy đủ: `we_do.js`.

```js
app.get("/add/:a/:b", (req, res) => {
  const total = ____(req.params.a) + ____(req.params.b);
  res.send(`tổng: ${total}`);
});
```

Gợi ý: không đổi kiểu thì `"2" + "3"` ra gì?

Đáp án: `Number`, `Number`.

@@out we_do.txt

## Tự làm (You Do)

1. `/greet` và `/greet/:name` bằng một route (`you_do_1.js`).
2. `/docs/*path` trả mảng các đoạn đường dẫn (`you_do_2.js`).
3. Gộp GET và POST của `/tasks` bằng `app.route` (`you_do_3.js`).

@@out you_do_1.txt

@@out you_do_2.txt

@@out you_do_3.txt

# Lỗi hay gặp

**Route chung đứng trước route riêng** (`misconception_order.js`):

@@code misconception_order.js

@@out misconception_order.txt

`new` bị coi là một `id`. Đặt route cụ thể trước route có tham số.

**Cú pháp Express 4** (`broken_wildcard.js`):

@@code broken_wildcard.js

@@out broken_wildcard.txt

Lỗi ném ngay khi đăng ký route. Viết `/*splat`, hoặc `/{*splat}` nếu cần khớp cả `/`.

Hai hiểu sai: nghĩ `app.get` khớp mọi method (không, chỉ GET và HEAD), và nghĩ `req.query.page` là số (luôn là chuỗi, mảng, hoặc không có).

# Tóm tắt

- Route = method + đường dẫn + hàm; xét theo thứ tự.
- `req.params` và `req.query` chứa chuỗi.
- Express 5: `{/:name}`, `*path`.
- Không khớp thì 404.

Bài tiếp theo: `002-request-response`.
=====QUIZ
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
