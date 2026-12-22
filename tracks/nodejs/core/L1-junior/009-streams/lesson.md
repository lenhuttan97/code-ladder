---
title: "Stream: xử lý file lớn từng mảnh"
track: nodejs/core
level: L1
prereqs:
  - tracks/nodejs/core/L1-junior/007-events-emitter
  - tracks/nodejs/core/L1-junior/008-buffers
status: verified
scene3d: null
sources:
  - https://nodejs.org/docs/latest/api/stream.html  # Readable, Writable, Transform, pipeline, backpressure
  - https://nodejs.org/docs/latest/api/readline.html#rlsymbolasynciterator
  - https://nodejs.org/docs/latest/api/zlib.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Giải thích vì sao đọc file 5 GB bằng `readFile` thì hỏng còn stream thì không.
- Đọc stream bằng `for await...of`.
- Nối stream bằng `pipeline` và để nó lo lỗi.
- Đọc file văn bản lớn theo từng dòng.

# Giải thích

`readFile` ở bài 004 đưa **cả file** vào bộ nhớ rồi mới trả về. File 5 GB thì cần hơn 5 GB RAM, và phải đợi đọc xong mới làm được gì. **Stream** đưa dữ liệu tới từng **mảnh** (chunk), mặc định 64 KB với file. Dùng xong mảnh nào bỏ mảnh đó, nên bộ nhớ gần như không đổi dù file to cỡ nào.

## 1. Ba loại

| Loại | Vai trò | Ví dụ |
|---|---|---|
| **Readable** | nguồn | `createReadStream`, nội dung request |
| **Writable** | đích | `createWriteStream`, response |
| **Transform** | biến đổi ở giữa | nén `createGzip()` |

## 2. Đọc

`for await (const chunk of stream)` lấy lần lượt từng mảnh; mỗi mảnh là một Buffer. Đặt `encoding: "utf8"` thì mỗi mảnh là chuỗi, và Node.js tự giữ lại nửa chữ có dấu bị cắt (vấn đề ở bài 008).

## 3. `pipeline`

`await pipeline(source, transform, destination)` từ `node:stream/promises` nối các stream lại và lo ba việc khó:

- **Lỗi**: một khâu hỏng thì đóng mọi khâu và ném lỗi ra cho bạn bắt.
- **Kết thúc**: chờ tới khi đích ghi xong.
- **Backpressure**: đọc nhanh hơn ghi thì tạm dừng đọc, để dữ liệu không dồn ứ trong RAM.

Cách cũ `source.pipe(destination)` không chuyển lỗi giữa các khâu; dùng `pipeline`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy trong thư mục tạm.

## Ví dụ mẫu (I Do): `big_file.js`

Tạo file 20 MB, đếm byte bằng stream, rồi nén.

```js
import { createReadStream, createWriteStream } from "node:fs";
import { stat } from "node:fs/promises";
import { Readable } from "node:stream";
import { pipeline } from "node:stream/promises";
import { createGzip } from "node:zlib";

function* lines(count) {
  for (let i = 0; i < count; i++) {
    yield "0123456789012345678\n".repeat(1000);
  }
}

await pipeline(Readable.from(lines(1000)), createWriteStream("big.log"));

let chunks = 0;
let bytes = 0;
let largest = 0;
for await (const chunk of createReadStream("big.log")) {
  chunks++;
  bytes += chunk.length;
  largest = Math.max(largest, chunk.length);
}
console.log("Byte:", bytes, "- mảnh lớn nhất:", largest);
console.log("Hơn 300 mảnh:", chunks > 300);

await pipeline(createReadStream("big.log"), createGzip(), createWriteStream("big.log.gz"));
console.log("Nén còn dưới 1%:", (await stat("big.log.gz")).size < bytes / 100);
```

Kết quả:

```text
Byte: 20000000 - mảnh lớn nhất: 65536
Hơn 300 mảnh: true
Nén còn dưới 1%: true
```

Vì sao viết thế này?

- Không lúc nào có quá 64 KB của file trong một mảnh. File 20 GB cũng chạy với code này.
- `function*` sinh dữ liệu dần dần, `Readable.from` biến nó thành stream. Tạo sẵn chuỗi 20 MB thì mất ý nghĩa.
- Đọc → nén → ghi chạy gối nhau: mảnh đầu đã được nén trong khi phần sau chưa đọc.
- `await pipeline` xong là file đã ghi đủ, đọc kích thước được ngay.

## Cùng làm (We Do): `we_do_errors_only.js`

Yêu cầu: đọc file nhật ký theo **dòng**, đếm dòng chứa `ERROR`.

Điền các chỗ trống. Gợi ý: mảnh có thể cắt giữa dòng, nên cần công cụ gom thành dòng giúp.

```js
const reader = createInterface({ input: ____("app.log") });
let errors = 0;
for ____ (const line of reader) {
  if (____) errors++;
}
```

Đáp án (`we_do_errors_only.js`):

```js
import { createReadStream } from "node:fs";
import { writeFile } from "node:fs/promises";
import { createInterface } from "node:readline";

await writeFile("app.log", "INFO mở máy\nERROR hết đĩa\nINFO xong\nERROR mất mạng");

const reader = createInterface({ input: createReadStream("app.log") });
let errors = 0;
for await (const line of reader) {
  if (line.startsWith("ERROR")) errors++;
}
console.log("Số lỗi:", errors);
```

Kết quả:

```text
Số lỗi: 2
```

`readline` nhớ phần dòng dở của mảnh trước và ghép với mảnh sau. Dòng cuối không có dấu xuống dòng vẫn được tính.

## Tự làm (You Do)

1. **`you_do_1_upper.js`** — viết hàm `async function* upper(source)` đổi từng mảnh sang chữ hoa, đặt giữa một `pipeline`. Nội dung `xin chào`. Kết quả trong file: `XIN CHÀO`.
2. **`you_do_2_gunzip.js`** — nén `"nội dung"` vào file rồi giải nén bằng `createGunzip` và in ra. Kết quả: `nội dung`.
3. **`you_do_3_first_lines.js`** — in 2 dòng đầu của một file rồi dừng đọc (`break`). File có `a`, `b`, `c`. Kết quả: `a`, `b`.

# Lỗi hay gặp

## 1. Không bắt lỗi của stream

Sai (`broken_missing_file.js`):

```js
import { createReadStream } from "node:fs";

const stream = createReadStream("khong-co.txt");
stream.on("data", (chunk) => console.log(chunk.length));
```

Lỗi thật:

```text
Error: ENOENT: no such file or directory, open 'khong-co.txt'
```

Vì sao: stream phát sự kiện `error`, không ai nghe thì chương trình dừng (bài 007). Cách sửa: `for await` hoặc `pipeline` trong `try`/`catch`.

## 2. Gom hết các mảnh lại

`chunks.push(chunk)` rồi `Buffer.concat(chunks)` ở cuối: cả file lại nằm trong RAM, stream thành vô ích. Cách sửa: xử lý từng mảnh; thật sự cần cả file và file nhỏ thì dùng `readFile` cho gọn.

## 3. Đọc file ngay sau `pipe`

Đoạn này đọc khi chưa ghi xong (`wrong_not_finished.js`):

```js
import { createWriteStream } from "node:fs";
import { readFile } from "node:fs/promises";

const output = createWriteStream("out.txt");
output.write("dữ liệu");
output.end();
console.log("Đọc được:", (await readFile("out.txt", "utf8").catch(() => "chưa có file")) === "dữ liệu" ? "đủ" : "chưa đủ hoặc may rủi");
```

Vì sao: `end()` chỉ báo "hết dữ liệu", việc ghi còn đang chạy, nên kết quả tùy lúc. Cách sửa: `await pipeline(...)`, hoặc chờ sự kiện `finish`.

# Tóm tắt

- Stream xử lý từng mảnh, bộ nhớ không tăng theo kích thước file.
- `for await` để đọc; `readline` để đọc theo dòng.
- `pipeline` nối các khâu, lo lỗi, kết thúc và backpressure.
- File nhỏ thì `readFile` đơn giản hơn.

Bài tiếp theo: `010-http-module-server` — request và response cũng là stream.
