---
title: "Mini-project: trang giới thiệu"
track: nodejs/express
level: L1
prereqs:
  - tracks/nodejs/express/L1-junior/001-first-server-and-routing
  - tracks/nodejs/express/L1-junior/002-request-response
  - tracks/nodejs/express/L1-junior/003-middleware
  - tracks/nodejs/express/L1-junior/004-static-files-templates
status: verified
scene3d: null
sources:
  - https://expressjs.com/en/starter/basic-routing.html  # route cơ bản
  - https://expressjs.com/en/guide/using-middleware.html  # thứ tự middleware
  - https://expressjs.com/en/starter/static-files.html  # express.static
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dựng server ba route, một middleware log và một thư mục tĩnh.
2. Tách việc tạo `app` khỏi việc mở cổng.
3. Ghi log mã trạng thái sau khi đã trả lời.
4. Viết test bằng `node:test`.

# Giải thích

Bốn bài trước đủ để làm một trang nhỏ. Hai ý mới:

- `createApp()` **trả về** `app`, không gọi `listen`. File chạy thật và file test đều dùng nó.
- Mã trạng thái chỉ biết sau khi route chạy. Sự kiện `finish` của `res` báo lúc phản hồi đã gửi xong:

```js
res.on("finish", () => log(`${req.method} ${req.originalUrl} ${res.statusCode}`));
next();
```

# Ví dụ

`bash code/run.sh` chạy các ví dụ rồi chạy test.

## Ví dụ mẫu (I Do): ba trang

`public/style.css`:

```css
body { font-family: sans-serif; }
```

`app.js`:

```javascript
import path from "node:path";
import express from "express";

const team = [
  { id: "code_ladder", name: "Code Ladder", role: "tác giả" },
  { id: "b", name: "B", role: "người góp ý" },
];

const escape = (text) => String(text).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const page = (title, body) =>
  `<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="/style.css"><title>${escape(title)}</title>${body}`;

export function createApp(log = console.log) {
  const app = express();

  app.use((req, res, next) => {
    const started = process.hrtime.bigint();
    res.on("finish", () => {
      const ms = Number(process.hrtime.bigint() - started) / 1e6;
      log(`${req.method} ${req.originalUrl} ${res.statusCode}${ms < 1000 ? "" : " chậm"}`);
    });
    next();
  });
  app.use(express.static(path.join(import.meta.dirname, "public")));

  app.get("/", (req, res) => res.send(page("Giới thiệu", "<h1>Code Ladder</h1>")));
  app.get("/team", (req, res) => {
    const items = team.map((m) => `<li><a href="/team/${m.id}">${escape(m.name)}</a></li>`).join("");
    res.send(page("Nhóm", `<ul>${items}</ul>`));
  });
  app.get("/team/:id", (req, res) => {
    const member = team.find((m) => m.id === req.params.id);
    if (!member) {
      res.status(404).send(page("Không thấy", "<h1>404</h1>"));
      return;
    }
    res.send(page(member.name, `<h1>${escape(member.name)}</h1><p>${escape(member.role)}</p>`));
  });

  return app;
}
```

- Dữ liệu đi qua `escape` trước khi vào HTML.
- Route `/team/:id` trả 404 khi không có người đó.
- Log nhận hàm `log` từ ngoài, nên test bắt được dòng log.

`serve.js` gọi server như các bài trước:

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

`main.js`:

```javascript
import { createApp } from "./app.js";
import { demo } from "./serve.js";

await demo(createApp((line) => console.log(`  [log] ${line}`)), [
  ["GET", "/team/code_ladder"],
  ["GET", "/team/x"],
  ["GET", "/style.css"],
]);
```

```
  [log] GET /team/code_ladder 200
GET /team/code_ladder -> 200 <!doctype html><meta charset="utf-8"><link rel="stylesheet" href="/style.css"><title>Code Ladder</title><h1>Code Ladder</h1><p>tác giả</p>
  [log] GET /team/x 404
GET /team/x -> 404 <!doctype html><meta charset="utf-8"><link rel="stylesheet" href="/style.css"><title>Không thấy</title><h1>404</h1>
  [log] GET /style.css 200
GET /style.css -> 200 body { font-family: sans-serif; }
```

Test chạy server ở cổng trống, gọi bằng `fetch` và so kết quả:

```javascript
import assert from "node:assert/strict";
import { once } from "node:events";
import { after, before, test } from "node:test";
import { createApp } from "./app.js";

const lines = [];
let server;
let base;

before(async () => {
  server = createApp((line) => lines.push(line)).listen(0);
  await once(server, "listening");
  base = `http://localhost:${server.address().port}`;
});
after(() => {
  server.closeAllConnections();
  server.close();
});

test("home and team answer 200 with HTML", async () => {
  for (const path of ["/", "/team"]) {
    const response = await fetch(base + path);
    assert.equal(response.status, 200);
    assert.match(response.headers.get("content-type"), /text\/html/);
  }
});

test("unknown member is 404", async () => {
  assert.equal((await fetch(`${base}/team/nobody`)).status, 404);
});

test("static file is served and logged", async () => {
  const response = await fetch(`${base}/style.css`);
  assert.equal(response.status, 200);
  await response.text();
  assert.ok(lines.includes("GET /style.css 200"));
});
```

`app.test.js` không so output vì dòng thời gian của `node --test` đổi mỗi lần.

## Cùng làm (We Do): trang theo tên

File đầy đủ: `we_do.js`.

`/about` và `/contact` dùng chung một route; tên khác thì 404.

```js
app.get("/:page", (req, res, ____) => {
  const text = Object.____(pages, req.params.page) ? pages[req.params.page] : undefined;
  if (!text) {
    ____();
    return;
  }
  res.send(text);
});
```

Gợi ý: vì sao không viết thẳng `pages[req.params.page]`?

Đáp án: `next`, `hasOwn`, `next`. Object thường có sẵn khóa kế thừa như `constructor`.

```
GET /contact -> 200 Liên hệ: codeladder@example.com
GET /constructor -> 404 không có trang này
```

## Tự làm (You Do)

1. Đếm lượt xem mỗi đường dẫn thành công (`you_do_1.js`).
2. Chuyển `/about/` thành `/about` bằng 301 (`you_do_2.js`).
3. Trang 404 trả JSON ghi đường dẫn (`you_do_3.js`).

```
GET / -> 200 chủ
GET / -> 200 chủ
GET /missing -> 404
GET /stats -> 200 {"/":2}
```

```
GET /about/ -> 301 Moved Permanently. Redirecting to /about
GET /about -> 200 giới thiệu
```

```
GET /a/b -> 404 {"error":"NOT_FOUND","path":"/a/b"}
```

# Lỗi hay gặp

**Đặt log sau thư mục tĩnh** (`misconception_static_first.js`):

```
GET /style.css -> 200 body { font-family: sans-serif; }
  [log] /
GET / -> 200 chủ
```

File tĩnh đã trả lời nên không có dòng log cho `/style.css`.

**Nhập sai tên file** (`broken_import.js`):

```
node:internal/modules/esm/resolve:272
    throw new ERR_MODULE_NOT_FOUND(
          ^

Error [ERR_MODULE_NOT_FOUND]: Cannot find module 'ap.js' imported from broken_import.js
  code: 'ERR_MODULE_NOT_FOUND',
  url: 'ap.js'
}
```

Với ES module phải ghi đủ tên và đuôi `.js`.

Hai hiểu sai: đọc `res.statusCode` ngay trước `next()` rồi tưởng đó là mã cuối (luôn 200 lúc đó), và gọi `listen` ngay trong file tạo app nên test mở hai server.

# Tóm tắt

- Tạo app và mở cổng là hai việc.
- Log ở đầu chuỗi, ghi khi `finish`.
- Escape mọi dữ liệu vào HTML.
- Test qua HTTP thật trên cổng trống.

Bài tiếp theo: `006-rest-api`.
