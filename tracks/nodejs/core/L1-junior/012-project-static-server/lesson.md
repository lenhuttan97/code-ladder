---
title: "Mini-project: server file tĩnh"
track: nodejs/core
level: L1
prereqs:
  - tracks/nodejs/core/L1-junior/009-streams
  - tracks/nodejs/core/L1-junior/010-http-module-server
  - tracks/nodejs/core/L1-junior/011-fetch-http-client
status: verified
scene3d: null
sources:
  - https://nodejs.org/en/learn/http/anatomy-of-an-http-transaction
  - https://nodejs.org/docs/latest/api/path.html#pathresolvepaths
  - https://owasp.org/www-community/attacks/Path_Traversal
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Phục vụ một thư mục HTML, CSS, ảnh qua HTTP bằng stream.
- Gửi đúng `Content-Type` cho từng loại file.
- Chặn yêu cầu đọc file nằm ngoài thư mục cho phép.
- Kiểm tra server bằng chương trình, gồm cả trường hợp tấn công.

# Giải thích

Bài này khép lại L1. Server file tĩnh nhận `/style.css` và trả nội dung file `public/style.css`. Nghe đơn giản, nhưng có một lỗ hổng rất nổi tiếng.

## 1. Từ địa chỉ tới file

1. Lấy `pathname`, giải mã `%20` thành dấu cách bằng `decodeURIComponent`.
2. `/` hay đường dẫn kết thúc bằng `/` thì thêm `index.html`.
3. Ghép với thư mục gốc.

## 2. Path traversal

Ai đó gửi `/..%2f..%2f.env`. Ghép thẳng thì ra `public/../../.env`: file bí mật nằm **ngoài** thư mục công khai. Đó là tấn công **path traversal**.

Cách chặn: tính đường dẫn tuyệt đối bằng `resolve`, rồi kiểm tra nó có **bắt đầu** bằng thư mục gốc kèm dấu ngăn cách không. Không thì trả 404. Đừng cố xóa chuỗi `..` bằng tay; có quá nhiều cách viết khác nhau.

Cách này chưa xét liên kết tượng trưng (symlink) nằm trong thư mục công khai; đừng đặt symlink trỏ ra ngoài ở đó.

## 3. `Content-Type`

Trình duyệt dựa vào header này, không dựa vào đuôi file. CSS gửi với kiểu sai sẽ bị bỏ qua. Loại không biết thì dùng `application/octet-stream`, trình duyệt sẽ tải về.

# Ví dụ

Các file nằm trong `code/`, thư mục công khai là `code/public/`. `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `static-server.js`

```js
import { createReadStream } from "node:fs";
import { stat } from "node:fs/promises";
import { createServer } from "node:http";
import { extname, join, resolve, sep } from "node:path";
import { pipeline } from "node:stream/promises";

const TYPES = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".png": "image/png",
};

export function toFilePath(root, pathname) {
  let decoded;
  try {
    decoded = decodeURIComponent(pathname);
  } catch {
    return null;
  }
  if (decoded.includes("\0")) return null;
  if (decoded.endsWith("/")) decoded += "index.html";
  const file = resolve(join(root, decoded));
  return file.startsWith(resolve(root) + sep) ? file : null;
}

function sendText(response, status, text) {
  response.writeHead(status, { "Content-Type": "text/plain; charset=utf-8" });
  response.end(text);
}

export function createStaticServer(root) {
  return createServer(async (request, response) => {
    if (request.method !== "GET" && request.method !== "HEAD") {
      sendText(response, 405, "Chỉ hỗ trợ GET");
      return;
    }
    const file = toFilePath(root, request.url.split("?")[0]);
    const info = file && (await stat(file).catch(() => null));
    if (!info?.isFile()) {
      sendText(response, 404, "Không tìm thấy");
      return;
    }
    response.writeHead(200, {
      "Content-Type": TYPES[extname(file).toLowerCase()] ?? "application/octet-stream",
      "Content-Length": info.size,
    });
    if (request.method === "HEAD") {
      response.end();
      return;
    }
    try {
      await pipeline(createReadStream(file), response);
    } catch (error) {
      console.error("Gửi dở dang:", error.code);
    }
  });
}
```

Khởi động bằng `serve.js`:

```js
import { join } from "node:path";
import { createStaticServer } from "./static-server.js";

const port = Number(process.env.PORT ?? 3000);
const root = join(import.meta.dirname, "public");
createStaticServer(root).listen(port, () => console.log(`http://localhost:${port}`));
```

Vì sao viết thế này?

- `toFilePath` là hàm thuần, kiểm tra được nhiều kiểu tấn công mà không cần mở server.
- So với `resolve(root) + sep`: thiếu `sep` thì thư mục `public-secret` cũng "bắt đầu bằng" `public`.
- Địa chỉ xấu và file không có đều trả 404 giống nhau, để không tiết lộ file nào có thật.
- `pipeline` tới `response`: file video 2 GB vẫn chỉ tốn vài chục KB bộ nhớ.
- Khách đóng trình duyệt giữa chừng là chuyện thường, nên bắt lỗi của `pipeline` thay vì để server dừng.

## Kiểm tra: `check.js`

```js
import { once } from "node:events";
import { request } from "node:http";
import { createStaticServer } from "./static-server.js";

const server = createStaticServer("public").listen(0);
await once(server, "listening");
const { port } = server.address();

// http.request sends the path as written; fetch would clean up "..".
async function get(path, method = "GET") {
  const [response] = await once(request({ port, path, method }).end(), "response");
  let size = 0;
  for await (const chunk of response) size += chunk.length;
  console.log(method, path, response.statusCode, response.headers["content-type"], size);
}

await get("/");
await get("/style.css");
await get("/style.css?v=2", "HEAD");
await get("/khong-co.html");
await get("/../package.json");
await get("/..%2fpackage.json");
await get("/%");
await get("/", "POST");
server.close();
```

```text
GET / 200 text/html; charset=utf-8 72
GET /style.css 200 text/css; charset=utf-8 20
HEAD /style.css?v=2 200 text/css; charset=utf-8 0
GET /khong-co.html 404 text/plain; charset=utf-8 18
GET /../package.json 404 text/plain; charset=utf-8 18
GET /..%2fpackage.json 404 text/plain; charset=utf-8 18
GET /% 404 text/plain; charset=utf-8 18
POST / 405 text/plain; charset=utf-8 20
```

`package.json` có thật, nằm ngay ngoài `public/`, và cả hai cách tấn công đều nhận 404. Kiểm tra bằng `fetch` sẽ không thấy lỗi dù code có lỗ hổng, vì `fetch` tự rút gọn `..` trước khi gửi.

## Cùng làm (We Do): bộ nhớ đệm, `we_do_cache.js`

Yêu cầu: gửi header `ETag` tính từ kích thước và thời điểm sửa file. Trình duyệt gửi lại nó trong `If-None-Match`; giống nhau thì trả **304**, không gửi nội dung.

Điền các chỗ trống. Gợi ý: 304 nghĩa là "bản bạn đang giữ vẫn đúng", vậy có cần gửi nội dung không?

```js
function makeEtag(info) {
  return `"${info.size}-${____}"`;
}

const etag = makeEtag(await stat(file));
if (request.headers["____"] === etag) {
  response.writeHead(____).____();
  return;
}
response.writeHead(200, { ____: etag });
```

Đáp án (`we_do_cache.js`):

```js
import { once } from "node:events";
import { createReadStream } from "node:fs";
import { stat } from "node:fs/promises";
import { createServer } from "node:http";

const file = "public/style.css";

function makeEtag(info) {
  return `"${info.size}-${info.mtimeMs}"`;
}

const server = createServer(async (request, response) => {
  const etag = makeEtag(await stat(file));
  if (request.headers["if-none-match"] === etag) {
    response.writeHead(304).end();
    return;
  }
  response.writeHead(200, { ETag: etag });
  createReadStream(file).pipe(response);
}).listen(0);

await once(server, "listening");
const url = `http://localhost:${server.address().port}`;
const first = await fetch(url);
console.log(first.status, (await first.text()).length);
const second = await fetch(url, { headers: { "If-None-Match": first.headers.get("etag") } });
console.log(second.status, (await second.text()).length);
server.close();
```

Kết quả:

```text
200 20
304 0
```

Lần hai không gửi byte nội dung nào. File đổi thì `mtimeMs` đổi, `ETag` khác, và trình duyệt nhận bản mới.

## Tự làm (You Do)

1. **`you_do_1_paths.js`** — kiểm tra `toFilePath("public", ...)` với `"/"`, `"/a/b.css"`, `"/../x"`, `"/..%2f..%2fetc/passwd"`. In `true` nếu được phép, `false` nếu bị chặn. Kết quả: `true true false false`.
2. **`you_do_2_size.js`** — viết hàm đổi số byte thành chữ: `900` thành `900 B`, `2048` thành `2.0 KB`. Kết quả: `900 B`, `2.0 KB`.
3. Thêm trang `404.html` riêng: file có trong `public/` thì gửi nó với mã 404.

# Lỗi hay gặp

## 1. Ghép thẳng địa chỉ vào đường dẫn

Đoạn này cho đọc file ngoài thư mục (`wrong_traversal.js`):

```js
import { readFile } from "node:fs/promises";
import { join } from "node:path";

const requested = decodeURIComponent("/..%2fpackage.json");
const text = await readFile(join("public", requested), "utf8");
console.log("Đọc được:", JSON.parse(text).name);
```

Kết quả:

```text
Đọc được: static-server
```

Vì sao: `join` xử lý `..` đúng như hệ điều hành, tức là đi lên thư mục cha. Cách sửa: `toFilePath`, kiểm tra sau khi `resolve`.

## 2. Dùng `readFile` để gửi file

Chạy tốt với CSS, tới file video thì mỗi người xem tốn 2 GB RAM. Cách sửa: stream.

## 3. Mọi file đều là `text/html`

CSS không áp dụng, ảnh hiện thành chữ loằng ngoằng. Cách sửa: tra theo đuôi file.

# Tóm tắt

- Đổi địa chỉ thành đường dẫn tuyệt đối rồi kiểm tra nằm trong thư mục gốc.
- Stream nội dung bằng `pipeline`, gửi đúng `Content-Type` và `Content-Length`.
- `ETag` và 304 để khỏi gửi lại file chưa đổi.
- Kiểm tra cả đường tấn công, bằng công cụ gửi đường dẫn nguyên văn.

Đây là bài cuối L1. Trong dự án thật, file tĩnh thường do CDN hay nginx phục vụ. L2 bắt đầu với `013-debugging-inspector`; muốn viết API: `nodejs/express`.
