---
title: "Middleware"
track: nodejs/express
level: L1
prereqs:
  - tracks/nodejs/express/L1-junior/002-request-response
status: verified
scene3d: null
sources:
  - https://expressjs.com/en/guide/using-middleware.html  # middleware ứng dụng, router, next(), thứ tự
video:
  youtube: null
  tiktok: null
---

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

## Ví dụ mẫu (I Do): log và khóa API

`app.js`:

```javascript
import express from "express";
import { demo } from "./serve.js";

const app = express();

app.use((req, res, next) => {
  console.log(`  [log] ${req.method} ${req.path}`);
  next();
});

function requireKey(req, res, next) {
  if (req.get("x-api-key") !== "demo-key") {
    res.status(401).json({ error: "NO_KEY" });
    return; // answered: do not call next()
  }
  req.user = "Code Ladder";
  next();
}

app.get("/public", (req, res) => res.send("ai cũng xem được"));
app.get("/private", requireKey, (req, res) => res.send(`xin chào ${req.user}`));

await demo(app, [
  ["GET", "/public"],
  ["GET", "/private"],
  ["GET", "/private", { headers: { "x-api-key": "demo-key" } }],
  ["GET", "/missing"],
]);
```

```
  [log] GET /public
GET /public -> 200 ai cũng xem được
  [log] GET /private
GET /private -> 401 {"error":"NO_KEY"}
  [log] GET /private
GET /private -> 200 xin chào Code Ladder
  [log] GET /missing
GET /missing -> 404
```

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

```
GET / -> 200 request số 1
GET / -> 200 request số 2
```

## Tự làm (You Do)

1. `requireJson`: trả 415 khi request không phải JSON (`you_do_1.js`).
2. Hàm **tạo** middleware `count(name)` đếm lượt gọi từng route (`you_do_2.js`).
3. Router `/admin` có middleware riêng; xem `req.baseUrl` và `req.path` (`you_do_3.js`).

```
POST /notes -> 201 {"text":"mua sữa"}
POST /notes -> 415 {"error":"JSON_REQUIRED"}
```

```
GET /a -> 200 a
GET /a -> 200 a
GET /b -> 200 b
GET /stats -> 200 {"a":2,"b":1}
```

```
  [admin] /admin + /users
GET /admin/users -> 200 danh sách người dùng
GET /users -> 200 trang công khai
```

# Lỗi hay gặp

**Quên `next()`** (`misconception_no_next.js`):

```javascript
import express from "express";
import { demo } from "./serve.js";

const app = express();

app.use((req, res, next) => {
  console.log("  [log] đã ghi"); // next() is missing
});
app.get("/", (req, res) => res.send("trang chủ"));

try {
  await demo(app, [["GET", "/"]]);
} catch (error) {
  console.log(`GET / -> ${error.name}`);
  process.exit(0);
}
```

```
  [log] đã ghi
GET / -> TimeoutError
```

Không có lỗi nào phía server. Khách chờ tới khi hết hạn.

**Đăng ký sau route** (`misconception_order.js`):

```
GET / -> 200 trang chủ
  [log] chỉ chạy khi chưa route nào trả lời
GET /other -> 404
```

Với `/`, route đã trả lời nên log không chạy. Đặt log lên đầu.

**Đưa thứ không phải hàm** (`broken_not_function.js`):

```
node_modules/router/index.js:406
      throw new TypeError('argument handler must be a function')
            ^

TypeError: argument handler must be a function
```

Hay gặp khi `import` sai tên, hoặc viết `app.use(express.json)` rồi tưởng đã gọi: `express.json` là hàm **tạo** middleware, phải gọi `express.json()`.

# Tóm tắt

- Middleware: trả lời hoặc `next()`.
- Thứ tự đăng ký là thứ tự chạy.
- Gắn ở ứng dụng, đường dẫn, hoặc route.
- `Router` gom nhóm route.

Bài tiếp theo: `004-static-files-templates`.
