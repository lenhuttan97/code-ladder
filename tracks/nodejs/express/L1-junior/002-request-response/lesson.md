---
title: "Request và Response"
track: nodejs/express
level: L1
prereqs:
  - tracks/nodejs/express/L1-junior/001-first-server-and-routing
  - tracks/nodejs/javascript/L1-junior/018-json
status: verified
scene3d: null
sources:
  - https://expressjs.com/en/api.html#req  # req.params, req.query, req.body; res.status, res.json, res.location
  - https://expressjs.com/en/guide/migrating-5.html  # req.body là undefined khi chưa có parser
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc body JSON bằng `express.json()`.
2. Trả JSON với đúng mã trạng thái và header.
3. Kiểm dữ liệu vào tối thiểu trước khi dùng.
4. Tránh gửi phản hồi hai lần.

# Giải thích

Bài 001 đọc đường dẫn. Phần còn lại của request là **body**, và câu trả lời có ba phần: mã, header, body. `nodejs/javascript#018` đã dạy JSON.

## 1. Body cần parser

Express không tự đọc body. `app.use(express.json())` đọc body có `Content-Type: application/json` và đặt vào `req.body`. Chưa có parser, hoặc request không phải JSON, thì `req.body` là `undefined`. JSON hỏng được trả 400 trước khi tới code của bạn.

## 2. Ba nguồn dữ liệu, đều không đáng tin

| Nguồn | Kiểu |
|---|---|
| `req.params` | chuỗi |
| `req.query` | chuỗi, mảng, hoặc `undefined` |
| `req.body` | bất cứ JSON nào khách gửi |

Kiểm trước khi dùng. Bài 007 làm việc này bằng schema.

## 3. Trả lời

```js
res.status(201).location("/tasks/2").json(task);
```

`status` và `location` chỉ chuẩn bị; `json`, `send`, `end` mới gửi. Mỗi request gửi đúng **một** lần.

# Ví dụ

`bash code/run.sh`. `serve.js` là phần gọi server như ở bài 001, thêm hàm `json` đóng gói body:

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

## Ví dụ mẫu (I Do): danh sách việc

`app.js`:

```javascript
import express from "express";
import { demo, json } from "./serve.js";

const app = express();
app.use(express.json()); // fills req.body for JSON requests

const tasks = [{ id: 1, title: "học Express", done: false }];

app.get("/tasks", (req, res) => {
  const done = req.query.done; // a string such as "true", or undefined
  res.json(done === undefined ? tasks : tasks.filter((t) => String(t.done) === done));
});

app.post("/tasks", (req, res) => {
  const title = req.body?.title;
  if (typeof title !== "string" || title.trim() === "") {
    res.status(400).json({ error: "TITLE_REQUIRED" });
    return;
  }
  const task = { id: tasks.length + 1, title: title.trim(), done: false };
  tasks.push(task);
  res.status(201).location(`/tasks/${task.id}`).json(task);
});

await demo(app, [
  ["GET", "/tasks?done=false"],
  ["POST", "/tasks", json({ title: "  viết test " })],
  ["POST", "/tasks", json({})],
  ["POST", "/tasks"],
  ["POST", "/tasks", { headers: { "content-type": "application/json" }, body: "{" }],
]);
```

```
GET /tasks?done=false -> 200 [{"id":1,"title":"học Express","done":false}]
POST /tasks -> 201 {"id":2,"title":"viết test","done":false}
POST /tasks -> 400 {"error":"TITLE_REQUIRED"}
POST /tasks -> 400 {"error":"TITLE_REQUIRED"}
POST /tasks -> 400
```

- `req.body?.title` xử lý được cả khi `req.body` là `undefined`.
- Thiếu trường, không có body: cùng một mã lỗi `TITLE_REQUIRED` mà client so được.
- Body `{` hỏng: 400 do parser, không tới route. (Express cũng in lỗi ra stderr.)

## Cùng làm (We Do): cập nhật cài đặt

File đầy đủ: `we_do.js`.

```js
app.use(express.____());
app.put("/settings/:name", (req, res) => {
  res.json({ name: req.____.name, value: req.____.value });
});
```

Đáp án: `json`, `params`, `body`.

```
PUT /settings/theme -> 200 {"name":"theme","value":"dark"}
```

## Tự làm (You Do)

1. `/sum?a=&b=` từ chối giá trị không phải số (`you_do_1.js`).
2. `/search?tag=a&tag=b` luôn xử lý như mảng (`you_do_2.js`).
3. Trả CSV dạng text với header `Cache-Control: no-store` (`you_do_3.js`).

```
GET /sum?a=2&b=3 -> 200 {"total":5}
GET /sum?a=2 -> 200 {"total":2}
GET /sum?a=hai -> 400 {"error":"NOT_A_NUMBER"}
```

```
GET /search -> 200 []
GET /search?tag=SQL -> 200 ["sql"]
GET /search?tag=SQL&tag=Git -> 200 ["sql","git"]
```

```
GET /report -> 200 id,title
1,SQL
```

# Lỗi hay gặp

**Quên parser** (`misconception_no_parser.js`):

```
POST /tasks -> 200 req.body = undefined
```

**Coi query là số, hoặc luôn là chuỗi** (`misconception_types.js`):

```javascript
import express from "express";
import { demo } from "./serve.js";

const app = express();

app.get("/sum", (req, res) => res.send(req.query.a + req.query.b));
app.get("/upper", (req, res) => res.send(req.query.name.toUpperCase()));

console.error = () => {}; // Express prints the stack of the failing request here

await demo(app, [
  ["GET", "/sum?a=1&b=2"],
  ["GET", "/upper?name=a&name=b"],
]);
```

```
GET /sum?a=1&b=2 -> 200 12
GET /upper?name=a&name=b -> 500
```

`"1" + "2"` là `"12"`. `?name=a&name=b` cho mảng, không có `toUpperCase`, và request thành 500.

**Gửi hai lần** (`misconception_twice.js`):

```
lần gửi thứ hai: ERR_HTTP_HEADERS_SENT
GET / -> 400 thiếu tên
```

Khách nhận phản hồi đầu; lần sau ném lỗi. Thêm `return` sau khi trả lời sớm.

**Cổng không hợp lệ** (`broken_port.js`):

```
node:net:2618
    validatePort(options.port, 'options.port');
    ^

RangeError [ERR_SOCKET_BAD_PORT]: options.port should be >= 0 and < 65536. Received type number (70000).
  code: 'ERR_SOCKET_BAD_PORT'
}
```

# Tóm tắt

- `express.json()` cho `req.body`; không có thì `undefined`.
- Mọi dữ liệu vào đều phải kiểm.
- `res.status(...).json(...)`, gửi một lần.
- Mã lỗi là chuỗi tiếng Anh ổn định để client so.

Bài tiếp theo: `003-middleware`.
