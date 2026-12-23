---
title: "File tĩnh và template"
track: nodejs/express
level: L1
prereqs:
  - tracks/nodejs/express/L1-junior/003-middleware
status: verified
scene3d: null
sources:
  - https://expressjs.com/en/starter/static-files.html  # express.static, tiền tố đường dẫn, dùng đường dẫn tuyệt đối
  - https://expressjs.com/en/guide/migrating-5.html  # dotfiles mặc định bị bỏ qua
  - https://expressjs.com/en/api.html  # app.engine, res.render
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phục vụ HTML, CSS bằng `express.static`.
2. Gắn thư mục tĩnh dưới một tiền tố và đặt cache.
3. Dùng đường dẫn tuyệt đối để không phụ thuộc thư mục chạy.
4. Chèn dữ liệu vào HTML mà không để lọt mã.

# Giải thích

Nhiều thứ không cần code xử lý: file CSS, ảnh, trang HTML cố định. `express.static(thư_mục)` là middleware gửi file trong thư mục đó; không thấy file thì gọi `next()`.

```js
app.use(express.static(path.join(import.meta.dirname, "public")));
app.use("/assets", express.static(publicDir, { maxAge: "1h" }));
```

`GET /css/site.css` đọc `public/css/site.css`. Tên thư mục `public` không nằm trong URL.

**Template** là HTML có chỗ trống để điền dữ liệu lúc chạy. Express cho đăng ký một "engine"; thư viện thường dùng có EJS, Pug. Bài này tự viết engine vài dòng để thấy nó làm gì.

# Ví dụ

`bash code/run.sh`. Thư mục tĩnh:

`public/index.html`:

```html
<!doctype html>
<meta charset="utf-8">
<title>Code Ladder</title>
<link rel="stylesheet" href="/css/site.css">
<h1>Code Ladder</h1>
```

```css
h1 { color: teal; }
```

## Ví dụ mẫu (I Do): trang chủ và API

`public/.secret` là một file giả chứa `SECRET=do-not-serve`.

`app.js`:

```javascript
import path from "node:path";
import express from "express";
import { demo } from "./serve.js";

const app = express();
const publicDir = path.join(import.meta.dirname, "public");

app.use(express.static(publicDir));
app.use("/assets", express.static(publicDir, { maxAge: "1h" }));

app.get("/api/status", (req, res) => res.json({ ok: true }));

await demo(app, [
  ["GET", "/"],
  ["GET", "/css/site.css"],
  ["GET", "/assets/css/site.css"],
  ["GET", "/.secret"],
  ["GET", "/..%2fapp.js"],
  ["GET", "/api/status"],
]);
```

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

```
GET / -> 200 <!doctype html>
<meta charset="utf-8">
<title>Code Ladder</title>
<link rel="stylesheet" href="/css/site.css">
<h1>Code Ladder</h1>
GET /css/site.css -> 200 h1 { color: teal; }
GET /assets/css/site.css -> 200 h1 { color: teal; }
GET /.secret -> 404
GET /..%2fapp.js -> 404
GET /api/status -> 200 {"ok":true}
```

- `/` tự trả `index.html`.
- Cùng file đọc được dưới hai đường dẫn.
- `.secret` trả 404: từ Express 5, file bắt đầu bằng dấu chấm mặc định không được phục vụ. Dù vậy đừng để bí mật trong thư mục tĩnh.
- `/..%2fapp.js` (tức `/../app.js`, mã hóa để `fetch` không tự rút gọn) không thoát ra ngoài được thư mục.

## Cùng làm (We Do): đặt tiền tố

File đầy đủ: `we_do.js`.

```js
app.use("____", express.static(path.join(import.meta.____, "public")));
```

Cần CSS ở `/static/css/site.css`. Đáp án: `/static`, `dirname`.

```
GET /static/css/site.css -> 200 h1 { color: teal; }
GET /css/site.css -> 404
```

## Tự làm (You Do)

1. Engine `.tpl` thay `{{name}}`, có **escape** (`you_do_1.js`, file `views/hello.tpl`).
2. Đặt `maxAge` một ngày, gọi lại với `If-None-Match` và xem mã (`you_do_2.js`).
3. Tắt `index.html` tự động và thêm trang 404 cuối cùng (`you_do_3.js`).

```text
<h1>Chào {{name}}</h1>
```

```javascript
import { readFile } from "node:fs/promises";
import path from "node:path";
import express from "express";
import { demo } from "./serve.js";

const escape = (text) =>
  String(text).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

const app = express();
app.engine("tpl", async (file, options, done) => {
  const template = await readFile(file, "utf8");
  done(null, template.replace(/\{\{(\w+)\}\}/g, (_, key) => escape(options[key] ?? "")));
});
app.set("views", path.join(import.meta.dirname, "views"));
app.set("view engine", "tpl");

app.get("/hello", (req, res) => res.render("hello", { name: req.query.name ?? "bạn" }));

await demo(app, [
  ["GET", "/hello?name=Code%20Ladder"],
  ["GET", "/hello?name=%3Cscript%3E"],
]);
```

```
GET /hello?name=Code%20Ladder -> 200 <h1>Chào Code Ladder</h1>
GET /hello?name=%3Cscript%3E -> 200 <h1>Chào &lt;script&gt;</h1>
```

Tham số `<script>` thành chữ vô hại. Bỏ `escape` là trình duyệt sẽ chạy nó (lỗ hổng XSS).

```
200 public, max-age=86400
304
```

304 nghĩa là "bản bạn đang có vẫn đúng", không gửi lại nội dung.

```
GET / -> 404 không tìm thấy
GET /index.html -> 200 <!doctype html>
<meta charset="utf-8">
<title>Code Ladder</title>
<link rel="stylesheet" href="/css/site.css">
<h1>Code Ladder</h1>
```

# Lỗi hay gặp

**Đường dẫn tương đối** (`misconception_relative.js`):

```javascript
import express from "express";
import { demo } from "./serve.js";

function createApp() {
  const app = express();
  app.use(express.static("public")); // relative to the folder you run node from
  return app;
}

console.log("chạy trong thư mục dự án:");
await demo(createApp(), [["GET", "/css/site.css"]]);
process.chdir("views");
console.log("chạy từ thư mục khác:");
await demo(createApp(), [["GET", "/css/site.css"]]);
```

```
chạy trong thư mục dự án:
GET /css/site.css -> 200 h1 { color: teal; }
chạy từ thư mục khác:
GET /css/site.css -> 404
```

`"public"` được tính từ thư mục bạn đứng khi chạy `node`, không phải thư mục chứa file. Dùng `import.meta.dirname`.

**Gọi thiếu thư mục** (`broken_no_path.js`):

```
node_modules/serve-static/index.js:39
    throw new TypeError('root path required')
          ^

TypeError: root path required
```

Hai hiểu sai nữa: nghĩ URL phải có `public/`, và đặt file do người dùng tải lên vào thư mục tĩnh (họ có thể tải lên một trang HTML độc hại và được phục vụ từ tên miền của bạn).

# Tóm tắt

- `express.static` gửi file, không thấy thì đi tiếp.
- Luôn dùng đường dẫn tuyệt đối.
- File dấu chấm bị bỏ qua, nhưng đừng để bí mật ở đó.
- Dữ liệu chèn vào HTML phải escape.

Bài tiếp theo: `005-project-hello-pages`.
