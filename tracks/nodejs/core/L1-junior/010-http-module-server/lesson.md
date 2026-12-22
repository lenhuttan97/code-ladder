---
title: "Server bằng module http"
track: nodejs/core
level: L1
prereqs:
  - tracks/nodejs/core/L1-junior/007-events-emitter
  - tracks/nodejs/core/L1-junior/009-streams
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/http.html
  - https://nodejs.org/en/learn/http/anatomy-of-an-http-transaction
  - https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tạo server trả JSON bằng `node:http`.
- Định tuyến theo phương thức và đường dẫn.
- Đọc nội dung JSON của request, giới hạn kích thước.
- Trả đúng mã trạng thái cho dữ liệu sai, không tìm thấy, và lỗi máy chủ.

# Giải thích

Trong dự án thật bạn sẽ dùng Express hay Fastify. Viết một lần bằng `node:http` để biết framework đang làm hộ những gì.

## 1. Một lượt HTTP

Máy khách gửi **request**: phương thức (`GET`, `POST`), đường dẫn, các header, và có thể có nội dung. Server gửi **response**: mã trạng thái, header, nội dung.

`createServer((request, response) => {...})` gọi hàm của bạn cho **mỗi** request. Quên gọi `response.end()` thì máy khách chờ mãi.

## 2. Request và response là stream

`request` là Readable: nội dung đến từng mảnh, phải đọc bằng `for await` rồi ghép. `response` là Writable. Khác biệt này là lý do ta học bài 009 trước.

## 3. Đọc địa chỉ

`request.url` là chuỗi như `/tasks?done=true`. Tách bằng lớp `URL` có sẵn: `new URL(request.url, "http://localhost")`, rồi đọc `pathname` và `searchParams.get("done")`.

## 4. Mã trạng thái

| Mã | Khi nào |
|---|---|
| 200, 201 | được; đã tạo mới |
| 400 | dữ liệu gửi lên sai |
| 404 | không có |
| 405 | có đường dẫn nhưng sai phương thức |
| 413 | nội dung quá lớn |
| 500 | lỗi trong code của bạn |

Lỗi 500 chỉ trả một câu chung chung. Chi tiết ghi vào nhật ký, không gửi ra ngoài: thông báo lỗi có thể lộ đường dẫn và cấu trúc hệ thống.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả trên một cổng trống.

## Ví dụ mẫu (I Do): `app.js`

```js
import { createServer } from "node:http";

const MAX_BODY = 1000;

class HttpError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

async function readJson(request) {
  const chunks = [];
  let size = 0;
  for await (const chunk of request) {
    size += chunk.length;
    if (size > MAX_BODY) throw new HttpError(413, "Nội dung quá lớn");
    chunks.push(chunk);
  }
  try {
    return JSON.parse(Buffer.concat(chunks).toString("utf8"));
  } catch {
    throw new HttpError(400, "JSON không hợp lệ");
  }
}

function sendJson(response, status, data) {
  response.writeHead(status, { "Content-Type": "application/json; charset=utf-8" });
  response.end(JSON.stringify(data));
}

export function createApp() {
  const tasks = [{ id: 1, title: "Học http" }];

  async function route(request, response) {
    const { pathname } = new URL(request.url, "http://localhost");
    if (pathname !== "/tasks") throw new HttpError(404, "Không tìm thấy");

    if (request.method === "GET") {
      sendJson(response, 200, tasks);
    } else if (request.method === "POST") {
      const { title } = (await readJson(request)) ?? {};
      if (typeof title !== "string" || title.trim() === "") {
        throw new HttpError(400, "Thiếu title");
      }
      const task = { id: tasks.length + 1, title: title.trim() };
      tasks.push(task);
      sendJson(response, 201, task);
    } else {
      throw new HttpError(405, "Phương thức không hỗ trợ");
    }
  }

  return createServer(async (request, response) => {
    try {
      await route(request, response);
    } catch (error) {
      if (!(error instanceof HttpError)) console.error(error);
      const status = error.status ?? 500;
      sendJson(response, status, { error: status === 500 ? "Lỗi máy chủ" : error.message });
    }
  });
}
```

Chương trình khởi động, file `server.js`, chạy bằng `node server.js`:

```js
import { createApp } from "./app.js";

const port = Number(process.env.PORT ?? 3000);
createApp().listen(port, () => console.log(`http://localhost:${port}/tasks`));
```

Thử bằng `check.js`, chương trình này tự mở server trên cổng trống, gọi vài request rồi đóng:

```js
import { once } from "node:events";
import { createApp } from "./app.js";

const server = createApp().listen(0);
await once(server, "listening");
const base = `http://localhost:${server.address().port}`;

async function call(method, path, body) {
  const response = await fetch(base + path, { method, body });
  console.log(method, path, response.status, await response.text());
}

await call("GET", "/tasks");
await call("POST", "/tasks", JSON.stringify({ title: " Học stream " }));
await call("POST", "/tasks", "{hỏng");
await call("POST", "/tasks", "null");
await call("POST", "/tasks", JSON.stringify({ title: "x".repeat(2000) }));
await call("DELETE", "/tasks");
await call("GET", "/users");
server.close();
```

```text
GET /tasks 200 [{"id":1,"title":"Học http"}]
POST /tasks 201 {"id":2,"title":"Học stream"}
POST /tasks 400 {"error":"JSON không hợp lệ"}
POST /tasks 400 {"error":"Thiếu title"}
POST /tasks 413 {"error":"Nội dung quá lớn"}
DELETE /tasks 405 {"error":"Phương thức không hỗ trợ"}
GET /users 404 {"error":"Không tìm thấy"}
```

Vì sao viết thế này?

- `createApp` tách khỏi `listen`, nên kiểm tra được trên cổng 0 (hệ điều hành chọn cổng trống).
- `route` chỉ ném `HttpError`; **một** chỗ đổi lỗi thành response. Lỗi lạ thành 500 với câu chung chung.
- `MAX_BODY` chặn kẻ gửi vài GB để làm đầy bộ nhớ.
- `null` là JSON hợp lệ; `?? {}` để tách `title` không bị lỗi.
- Hàm `async` trong `createServer` phải tự bắt lỗi: lỗi lọt ra ngoài sẽ làm cả server dừng.

## Cùng làm (We Do): lọc theo tham số, `we_do_query.js`

Yêu cầu: `GET /search?q=http` trả về các việc có tiêu đề chứa `q`, không phân biệt hoa thường; thiếu `q` thì 400.

Điền các chỗ trống. Gợi ý: tham số nằm trong `searchParams`, không có thì `get` trả về `null`.

```js
const url = new URL(____, "http://localhost");
const q = url.____.get("q");
if (____) {
  response.writeHead(____).end("Thiếu q");
  return;
}
const found = titles.filter((title) => ____);
response.end(JSON.stringify(found));
```

Đáp án (`we_do_query.js`):

```js
import { once } from "node:events";
import { createServer } from "node:http";

const titles = ["Học HTTP", "Học stream", "Đọc tài liệu http"];

const server = createServer((request, response) => {
  const url = new URL(request.url, "http://localhost");
  const q = url.searchParams.get("q");
  if (!q) {
    response.writeHead(400).end("Thiếu q");
    return;
  }
  const found = titles.filter((title) => title.toLowerCase().includes(q.toLowerCase()));
  response.end(JSON.stringify(found));
}).listen(0);

await once(server, "listening");
const base = `http://localhost:${server.address().port}`;
for (const query of ["?q=http", "?q=t%C3%A0i", ""]) {
  const response = await fetch(`${base}/search${query}`);
  console.log(response.status, await response.text());
}
server.close();
```

Kết quả:

```text
200 ["Học HTTP","Đọc tài liệu http"]
200 ["Đọc tài liệu http"]
400 Thiếu q
```

`searchParams` tự giải mã `t%C3%A0i` thành `tài`. Quên `return` sau khi trả 400 thì code chạy tiếp và ghi vào response đã đóng.

## Tự làm (You Do)

1. **`you_do_1_text.js`** — server trả `Xin chào, <tên>` theo `?name=`, mặc định `bạn`, kiểu `text/plain; charset=utf-8`. Gọi với `Lan` và không có tên. Kết quả: `Xin chào, Lan`, `Xin chào, bạn`.
2. **`you_do_2_id.js`** — `GET /tasks/2` trả về việc số 2, không có thì 404. Gợi ý: `/^\/tasks\/(\d+)$/` với `match`. Gọi `/tasks/2` và `/tasks/9`. Kết quả: `200 Học stream`, `404 Không có`.
3. Chạy `node server.js`, mở địa chỉ trong trình duyệt, xem tab Network. Tìm mã trạng thái và `Content-Type`.

# Lỗi hay gặp

## 1. Quên `response.end()`

Trình duyệt quay mãi. Vì sao: server chưa nói là đã xong. Cách sửa: mọi nhánh đều phải kết thúc response.

## 2. Trả lời hai lần

Sai (`broken_double_send.js`):

```js
import { ServerResponse } from "node:http";

const response = new ServerResponse({ method: "GET" });
response.writeHead(400).end("Thiếu q");
response.writeHead(200);
```

Lỗi thật:

```text
Error [ERR_HTTP_HEADERS_SENT]: Cannot write headers after they are sent to the client
```

Vì sao: thiếu `return` sau lần trả lời đầu. Cách sửa: `return` ngay sau `end`.

## 3. Cổng đang bận

Sai (`broken_port_in_use.js`):

```js
import { once } from "node:events";
import { createServer } from "node:http";

const first = createServer().listen(0);
await once(first, "listening");
createServer().listen(first.address().port);
```

Lỗi thật:

```text
Error: listen EADDRINUSE: address already in use
```

Vì sao: bản server cũ còn chạy ở terminal khác. Cách sửa: tắt nó (Ctrl-C), hoặc đổi `PORT`.

# Tóm tắt

- `createServer(handler)` gọi `handler` cho mỗi request; luôn `end`.
- Request là stream: ghép mảnh, giới hạn kích thước, rồi `JSON.parse` trong `try`.
- Một chỗ đổi lỗi thành mã trạng thái; 500 không lộ chi tiết.
- Tách tạo server khỏi `listen` để kiểm tra được.

Bài tiếp theo: `011-fetch-http-client` — đứng ở phía gọi.
