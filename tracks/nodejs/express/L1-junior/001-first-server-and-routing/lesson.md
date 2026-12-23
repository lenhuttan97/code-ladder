---
title: "Server đầu tiên và định tuyến"
track: nodejs/express
level: L1
prereqs:
  - tracks/nodejs/core/L1-junior/010-http-module-server
status: verified
scene3d: null
sources:
  - https://expressjs.com/en/starter/hello-world.html  # server nhỏ nhất (Express 5)
  - https://expressjs.com/en/guide/routing.html  # route theo method, tham số đường dẫn, app.route
  - https://expressjs.com/en/guide/migrating-5.html  # cú pháp đường dẫn mới: *splat, {/:name}
video:
  youtube: null
  tiktok: null
---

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

```javascript
import { once } from "node:events";

// Starts the app on a free port, sends each request, prints what came back and closes the server.
export async function demo(app, requests) {
  const server = app.listen(0);
  await once(server, "listening");
  const base = `http://localhost:${server.address().port}`;
  for (const [method, path, options = {}] of requests) {
    const response = await fetch(base + path, { method, signal: AbortSignal.timeout(500), ...options });
    const body = (await response.text()).trim();
    const html = response.status >= 400 && body.startsWith("<!DOCTYPE");
    console.log(`${method} ${path} -> ${response.status}${html || !body ? "" : " " + body}`);
  }
  server.closeAllConnections();
  server.close();
}

export const json = (data) => ({ headers: { "content-type": "application/json" }, body: JSON.stringify(data) });
```

Trong ứng dụng thật, bạn viết `app.listen(3000)` và để nó chạy.

## Ví dụ mẫu (I Do): danh sách sách

`app.js`:

```javascript
import express from "express";
import { demo } from "./serve.js";

const app = express();
const books = [
  { id: 1, title: "Học SQL", author: "Code Ladder" },
  { id: 2, title: "Học Git", author: "B" },
];

app.get("/", (req, res) => {
  res.send("Trang chủ");
});

app.get("/books", (req, res) => {
  const { author } = req.query; // ?author=...
  res.json(books.filter((book) => !author || book.author === author));
});

app.get("/books/:id", (req, res) => {
  const book = books.find((b) => b.id === Number(req.params.id)); // params are strings
  if (!book) {
    res.status(404).send("không có sách này");
    return;
  }
  res.json(book);
});

app.delete("/books/:id", (req, res) => {
  res.status(204).end();
});

await demo(app, [
  ["GET", "/"],
  ["GET", "/books?author=B"],
  ["GET", "/books/1"],
  ["GET", "/books/99"],
  ["DELETE", "/books/1"],
  ["POST", "/books"],
]);
```

```
GET / -> 200 Trang chủ
GET /books?author=B -> 200 [{"id":2,"title":"Học Git","author":"B"}]
GET /books/1 -> 200 {"id":1,"title":"Học SQL","author":"Code Ladder"}
GET /books/99 -> 404 không có sách này
DELETE /books/1 -> 204
POST /books -> 404
```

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

```
GET /add/2/3 -> 200 tổng: 5
```

## Tự làm (You Do)

1. `/greet` và `/greet/:name` bằng một route (`you_do_1.js`).
2. `/docs/*path` trả mảng các đoạn đường dẫn (`you_do_2.js`).
3. Gộp GET và POST của `/tasks` bằng `app.route` (`you_do_3.js`).

```
GET /greet -> 200 Chào bạn
GET /greet/Code%20Ladder -> 200 Chào Code Ladder
```

```
GET /docs/guide/routing/basic -> 200 ["guide","routing","basic"]
GET /docs -> 404
```

```
GET /tasks -> 200 danh sách
POST /tasks -> 201 đã tạo
PUT /tasks -> 404
```

# Lỗi hay gặp

**Route chung đứng trước route riêng** (`misconception_order.js`):

```javascript
import express from "express";
import { demo } from "./serve.js";

const app = express();

app.get("/books/:id", (req, res) => res.send(`sách số ${req.params.id}`));
app.get("/books/new", (req, res) => res.send("form thêm sách")); // never reached

await demo(app, [["GET", "/books/new"]]);
```

```
GET /books/new -> 200 sách số new
```

`new` bị coi là một `id`. Đặt route cụ thể trước route có tham số.

**Cú pháp Express 4** (`broken_wildcard.js`):

```javascript
import express from "express";

const app = express();

app.get("/*", (req, res) => res.send("mọi đường dẫn"));
```

```
node_modules/path-to-regexp/dist/index.js:108
                    throw new PathError(`Missing parameter name at index ${index}`, str);
                          ^

PathError [TypeError]: Missing parameter name at index 2: /*; visit https://git.new/pathToRegexpError for info
  originalPath: '/*'
}
```

Lỗi ném ngay khi đăng ký route. Viết `/*splat`, hoặc `/{*splat}` nếu cần khớp cả `/`.

Hai hiểu sai: nghĩ `app.get` khớp mọi method (không, chỉ GET và HEAD), và nghĩ `req.query.page` là số (luôn là chuỗi, mảng, hoặc không có).

# Tóm tắt

- Route = method + đường dẫn + hàm; xét theo thứ tự.
- `req.params` và `req.query` chứa chuỗi.
- Express 5: `{/:name}`, `*path`.
- Không khớp thì 404.

Bài tiếp theo: `002-request-response`.
