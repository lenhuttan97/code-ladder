---
title: "Đọc, ghi file bằng fs/promises và path"
track: nodejs/core
level: L1
prereqs:
  - tracks/nodejs/core/L1-junior/003-commonjs-vs-esm
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/fs.html#promises-api  # readFile, writeFile, readdir, mkdir
  - https://nodejs.org/docs/latest/api/path.html  # join, extname, basename
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đọc, ghi, ghi thêm file văn bản và JSON bằng `node:fs/promises`.
- Liệt kê thư mục và tạo thư mục lồng nhau.
- Ghép và tách đường dẫn bằng `node:path`.
- Xử lý trường hợp file không tồn tại mà không giấu lỗi khác.

# Giải thích

Bài 003 dạy nhập module có sẵn. Hai module dùng nhiều nhất là `node:fs` (file system) và `node:path`.

## 1. Chờ ổ đĩa bằng `await`

Đọc ổ đĩa chậm hơn tính toán rất nhiều. Các hàm trong `node:fs/promises` trả về một **promise**: lời hứa sẽ có kết quả. `await` chờ kết quả đó, trong lúc chờ Node.js làm được việc khác. Trong ESM, dùng `await` ngay ở mức ngoài cùng của file; trong hàm thì hàm phải là `async`.

Quên `await` thì bạn cầm lời hứa chứ không phải nội dung file.

## 2. Các hàm chính

| Hàm | Việc |
|---|---|
| `readFile(path, "utf8")` | đọc cả file thành chuỗi |
| `writeFile(path, text)` | ghi, **đè** nội dung cũ |
| `appendFile(path, text)` | ghi thêm vào cuối |
| `readdir(path)` | tên các mục trong thư mục |
| `mkdir(path, { recursive: true })` | tạo thư mục, kể cả cấp cha; có rồi thì thôi |
| `rm(path, { force: true })` | xóa file |

Bỏ `"utf8"` thì nhận **Buffer** (dãy byte, bài 008), không phải chuỗi.

## 3. Đường dẫn

Đường dẫn tương đối như `"data/a.txt"` tính từ **thư mục đang đứng khi gõ lệnh**, không phải từ file code. Muốn theo file code: `join(import.meta.dirname, "data", "a.txt")`.

`node:path`: `join` ghép đúng dấu ngăn cách của hệ điều hành, `basename` lấy tên file, `extname` lấy đuôi, `dirname` lấy thư mục.

## 4. Lỗi có mã

Lỗi của `fs` có thuộc tính `code`: `ENOENT` (không tồn tại), `EACCES` (không có quyền), `EEXIST` (đã có). Xử lý đúng mã mình biết, còn lại ném tiếp.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả trong một thư mục tạm.

## Ví dụ mẫu (I Do): `notes.js`

```js
import { appendFile, mkdir, readdir, readFile, writeFile } from "node:fs/promises";
import { basename, extname, join } from "node:path";

const folder = join("data", "notes");
await mkdir(folder, { recursive: true });

const file = join(folder, "monday.txt");
await writeFile(file, "Học fs\n");
await appendFile(file, "Học path\n");

const text = await readFile(file, "utf8");
const lines = text.trimEnd().split("\n");
console.log(lines.length, "dòng:", lines);

await writeFile(join(folder, "config.json"), JSON.stringify({ theme: "dark" }));
const config = JSON.parse(await readFile(join(folder, "config.json"), "utf8"));
console.log(config.theme);

for (const name of (await readdir(folder)).sort()) {
  console.log(name, "->", basename(name, extname(name)), extname(name));
}
```

Kết quả:

```text
2 dòng: [ 'Học fs', 'Học path' ]
dark
config.json -> config .json
monday.txt -> monday .txt
```

Vì sao viết thế này?

- `mkdir` trước khi ghi: `writeFile` không tự tạo thư mục.
- `trimEnd()` trước khi `split`, nếu không dấu xuống dòng cuối sinh thêm một dòng rỗng.
- `readdir` không hứa thứ tự, nên `sort()` để kết quả ổn định.
- `await` từng bước vì bước sau cần bước trước. Các việc độc lập thì chạy cùng lúc bằng `Promise.all`.

## Cùng làm (We Do): `we_do_counter.js`

Yêu cầu: đếm số lần chương trình được chạy, lưu trong `count.json`. Lần đầu chưa có file thì bắt đầu từ 0. Lỗi khác (ví dụ file hỏng) phải hiện ra.

Điền các chỗ trống. Gợi ý: chỉ một mã lỗi có nghĩa "chưa có file".

```js
async function loadCount(path) {
  try {
    return JSON.parse(____ readFile(path, ____)).count;
  } catch (error) {
    if (error.code === ____) return 0;
    ____;
  }
}
```

Đáp án (`we_do_counter.js`):

```js
import { readFile, writeFile } from "node:fs/promises";

async function loadCount(path) {
  try {
    return JSON.parse(await readFile(path, "utf8")).count;
  } catch (error) {
    if (error.code === "ENOENT") return 0;
    throw error;
  }
}

async function increase(path) {
  const count = (await loadCount(path)) + 1;
  await writeFile(path, JSON.stringify({ count }));
  return count;
}

console.log(await increase("count.json"), await increase("count.json"));

await writeFile("count.json", "{hỏng");
try {
  await increase("count.json");
} catch (error) {
  console.log(error.name);
}
```

Kết quả:

```text
1 2
SyntaxError
```

Trả về 0 cho mọi lỗi thì file hỏng bị ghi đè và mất số đếm. `throw error` để người dùng biết và cứu file.

## Tự làm (You Do)

1. **`you_do_1_copy.js`** — đọc `a.txt`, ghi bản viết hoa ra `b.txt`, in `b.txt`. Nội dung `xin chào`. Kết quả: `XIN CHÀO`.
2. **`you_do_2_sizes.js`** — tạo `x.txt` (3 byte) và `y.txt` (5 byte) trong một thư mục, in tên và kích thước bằng `stat(path).size`. Kết quả: `x.txt 3`, `y.txt 5`.
3. **`you_do_3_parallel.js`** — đọc ba file cùng lúc bằng `Promise.all`, in tổng số ký tự. Nội dung `a`, `bb`, `ccc`. Kết quả: `6`.

# Lỗi hay gặp

## 1. Quên `await`

Đoạn này in ra lời hứa (`wrong_no_await.js`):

```js
import { readFile, writeFile } from "node:fs/promises";

await writeFile("a.txt", "nội dung");
const text = readFile("a.txt", "utf8");
console.log(text);
await text;
```

Kết quả:

```text
Promise { <pending> }
```

Vì sao: `readFile` trả về promise ngay, chưa đọc xong. Cách sửa: `const text = await readFile(...)`.

## 2. File không tồn tại

Sai (`broken_not_found.js`):

```js
import { readFile } from "node:fs/promises";

await readFile("khong-co.txt", "utf8");
```

Lỗi thật:

```text
Error: ENOENT: no such file or directory, open 'khong-co.txt'
```

Vì sao: gõ sai tên hoặc đang đứng ở thư mục khác. Cách sửa: in `process.cwd()` để xem đang ở đâu; đường dẫn theo file code thì dùng `import.meta.dirname`.

## 3. Quên `"utf8"`

Đoạn này nhận byte (`wrong_encoding.js`):

```js
import { readFile, writeFile } from "node:fs/promises";

await writeFile("a.txt", "abc");
console.log(await readFile("a.txt"));
```

Kết quả:

```text
<Buffer 61 62 63>
```

Vì sao: không nói bảng mã thì Node.js trả về byte thô. Cách sửa: thêm `"utf8"`.

# Tóm tắt

- `node:fs/promises` với `await`; nhớ `"utf8"` khi đọc chữ.
- `writeFile` đè, `appendFile` thêm, `mkdir` với `recursive`.
- `join` để ghép đường dẫn; tương đối tính từ thư mục đang đứng.
- Bắt `ENOENT` riêng, lỗi khác ném tiếp.

Bài tiếp theo: `005-process-env-config` — cấu hình nằm ngoài code.
