title: Middleware
+ https://expressjs.com/en/guide/using-middleware.html  # middleware ứng dụng, router, next(), thứ tự

# Mục tiêu

Sau bài này, người học làm được:

1. Viết middleware và hiểu `next()`.
2. Gắn middleware cho cả ứng dụng, một đường dẫn hay một route.
3. Đoán thứ tự chạy.
4. Gom route bằng `express.Router`.

# Giải thích

`express.json()` ở bài 002 là một **middleware**: hàm chạy giữa lúc request tới và lúc trả lời.

```js
function name(req, res, next) { ... }
```

Nó có đúng hai lựa chọn: **trả lời** (chuỗi dừng ở đó) hoặc gọi **`next()`** (đi tiếp). Không làm việc nào thì request treo.

## Thứ tự

Express chạy middleware và route theo thứ tự `app.use` / `app.get` được gọi.

```text
request → log → requireKey → route
```

## Phạm vi

| Viết | Áp dụng |
|---|---|
| `app.use(fn)` | mọi request |
| `app.use("/admin", fn)` | đường dẫn bắt đầu bằng `/admin` |
| `app.get("/x", fn, handler)` | chỉ route đó |

`express.Router()` là một "ứng dụng con" có middleware và route riêng.

# Ví dụ

`bash code/run.sh`. `serve.js` như bài trước, thêm giới hạn 500 ms cho mỗi request:

@@code serve.js

## Ví dụ mẫu (I Do): log và khóa API

@@code app.js

@@out app.txt

- Log chạy cho mọi request, kể cả đường dẫn không tồn tại.
- `requireKey` chỉ gắn vào `/private`. Thiếu khóa: trả 401 và `return`, route không chạy.
- Middleware để dữ liệu lại trên `req` cho bước sau.

Khóa viết thẳng trong code chỉ để minh họa; thật thì đọc từ biến môi trường.

## Cùng làm (We Do): số thứ tự request

File đầy đủ: `we_do.js`.

```js
app.use((req, res, ____) => {
  req.id = ++last;
  res.set("X-Request-Id", String(req.id));
  ____();
});
```

Đáp án: `next`, `next`.

@@out we_do.txt

## Tự làm (You Do)

1. `requireJson`: trả 415 khi request không phải JSON (`you_do_1.js`).
2. Hàm **tạo** middleware `count(name)` đếm lượt gọi từng route (`you_do_2.js`).
3. Router `/admin` có middleware riêng; xem `req.baseUrl` và `req.path` (`you_do_3.js`).

@@out you_do_1.txt

@@out you_do_2.txt

@@out you_do_3.txt

# Lỗi hay gặp

**Quên `next()`** (`misconception_no_next.js`):

@@code misconception_no_next.js

@@out misconception_no_next.txt

Không có lỗi nào phía server. Khách chờ tới khi hết hạn.

**Đăng ký sau route** (`misconception_order.js`):

@@out misconception_order.txt

Với `/`, route đã trả lời nên log không chạy. Đặt log lên đầu.

**Đưa thứ không phải hàm** (`broken_not_function.js`):

@@out broken_not_function.txt

Hay gặp khi `import` sai tên, hoặc viết `app.use(express.json)` rồi tưởng đã gọi: `express.json` là hàm **tạo** middleware, phải gọi `express.json()`.

# Tóm tắt

- Middleware: trả lời hoặc `next()`.
- Thứ tự đăng ký là thứ tự chạy.
- Gắn ở ứng dụng, đường dẫn, hoặc route.
- `Router` gom nhóm route.

Bài tiếp theo: `004-static-files-templates`.
=====QUIZ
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
