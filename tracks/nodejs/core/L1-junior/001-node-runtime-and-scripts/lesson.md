---
title: "Node.js là gì và chạy script"
track: nodejs/core
level: L1
prereqs:
  - tracks/nodejs/javascript/L0-beginner/010-project-calculator
status: verified
scene3d: null
sources:
  - https://nodejs.org/en/learn/getting-started/introduction-to-nodejs
  - https://nodejs.org/en/learn/command-line/run-nodejs-scripts-from-the-command-line
  - https://nodejs.org/en/about/previous-releases  # bản LTS đang được hỗ trợ
  - https://nodejs.org/docs/latest/api/process.html  # argv, exitCode, stdout, stderr
  - https://nodejs.org/docs/latest/api/cli.html#--watch
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Giải thích Node.js là môi trường chạy JavaScript, không phải ngôn ngữ mới.
- Cài bản LTS và chạy script bằng `node file.js`.
- Đọc đối số dòng lệnh qua `process.argv`.
- Báo thành công hay thất bại bằng mã thoát, và chạy lại tự động bằng `--watch`.

# Giải thích

Ở track `nodejs/javascript` bạn đã gõ `node hello.js` để chạy bài tập. Giờ ta nhìn kỹ thứ tên `node` đó.

## 1. Ngôn ngữ và môi trường chạy

**JavaScript** là ngôn ngữ: `const`, hàm, mảng, object. Ngôn ngữ không tự đọc được file hay mở được trang web. Những khả năng đó do **môi trường chạy** (runtime) cung cấp:

| | Trình duyệt | Node.js |
|---|---|---|
| Chạy JavaScript | có | có |
| `document`, `window` | có | không |
| Đọc file, mở cổng mạng | không | có (`fs`, `http`) |
| `console.log`, `fetch`, `setTimeout` | có | có |

Node.js dùng V8, bộ máy JavaScript của Chrome, và thêm các module để làm việc với hệ điều hành.

## 2. Cài đặt

Tải ở https://nodejs.org hoặc dùng công cụ quản lý phiên bản. Chọn bản **LTS** (hỗ trợ dài hạn); tháng 12/2026 đó là Node.js 26. Kiểm tra: `node --version`. Bài học này chạy trên Node.js 22 trở lên.

## 3. Ba cách chạy

- `node`: mở **REPL**, gõ từng dòng và xem kết quả ngay. Thoát bằng `.exit`.
- `node app.js`: chạy một file.
- `node --watch app.js`: chạy, rồi tự chạy lại mỗi khi file thay đổi. Dừng bằng Ctrl-C.

## 4. `process`: chương trình đang chạy

`process` là object có sẵn, đại diện cho chương trình:

- `process.argv`: mảng đối số. Hai phần tử đầu là đường dẫn của `node` và của file; đối số thật bắt đầu từ vị trí 2.
- `process.exitCode = 1`: đặt **mã thoát**. 0 là thành công, khác 0 là thất bại. Chương trình gọi bạn (shell, CI) chỉ nhìn con số này.
- `console.error`: in ra luồng lỗi, tách khỏi kết quả thường.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `sum.js`

Chương trình cộng các số đưa vào từ dòng lệnh.

```js
const inputs = process.argv.slice(2);
const numbers = inputs.map(Number);

if (inputs.length === 0 || numbers.some(Number.isNaN)) {
  console.error("Cách dùng: node sum.js <số> <số> ...");
  process.exitCode = 1;
} else {
  const total = numbers.reduce((sum, n) => sum + n, 0);
  console.log(total);
}
```

Chạy `node sum.js 3 4 5`:

```text
12
```

Chạy `node sum.js 3 bốn` thì in cách dùng, và `echo $?` ngay sau đó cho `1`.

Vì sao viết thế này?

- `slice(2)` bỏ hai đường dẫn ở đầu.
- Đối số luôn là **chuỗi**, nên phải `Number`. Quên bước này, `3 4` cho `034`.
- `console.error` cho lời nhắc: nếu ai đó ghi kết quả vào file (`node sum.js 3 4 > out.txt`), lời nhắc không lẫn vào file.
- `process.exitCode = 1` để chương trình tự kết thúc bình thường. `process.exit(1)` dừng ngay lập tức, có thể cắt mất phần đang in dở.

## Cùng làm (We Do): `we_do_greet.js`

Yêu cầu: `node we_do_greet.js Lan --upper` in lời chào, có `--upper` thì viết hoa. Không có tên thì chào `bạn`.

Điền các chỗ trống. Gợi ý: tùy chọn bắt đầu bằng `--`, còn lại là tên.

```js
const args = process.argv.____;
const upper = args.____("--upper");
const name = args.find((arg) => ____) ?? "bạn";

const greeting = `Xin chào ${name}!`;
console.log(upper ? ____ : greeting);
```

Đáp án (`we_do_greet.js`):

```js
const args = process.argv.slice(2);
const upper = args.includes("--upper");
const name = args.find((arg) => !arg.startsWith("--")) ?? "bạn";

const greeting = `Xin chào ${name}!`;
console.log(upper ? greeting.toUpperCase() : greeting);
```

Chạy với `Lan --upper`:

```text
XIN CHÀO LAN!
```

Tìm theo dấu hiệu `--` nên `--upper Lan` cũng đúng, không phụ thuộc thứ tự. Khi có nhiều tùy chọn, dùng `parseArgs` có sẵn trong `node:util`.

## Tự làm (You Do)

1. **`you_do_1_runtime.js`** — in kiểu của `document` và của `process` bằng `typeof`. Đoán trước. Kết quả: `undefined object`.
2. **`you_do_2_max.js`** — in số lớn nhất trong các đối số. Chạy với `4 19 7`. Kết quả: `19`. Vì sao so chuỗi sẽ cho `7`?
3. Mở REPL, gõ `2 ** 10`, rồi `_ + 1`. `_` là gì?
4. Chạy `node --watch sum.js 1 2`, sửa file rồi lưu. Quan sát.

# Lỗi hay gặp

## 1. Dùng `document` trong Node.js

Sai (`broken_document.js`):

```js
document.querySelector("h1");
```

Lỗi thật:

```text
ReferenceError: document is not defined
```

Vì sao: Node.js không có trang web nào. Đoạn code đó dành cho trình duyệt. Cách sửa: chạy nó trong trang HTML.

## 2. Quên đổi đối số sang số

Đoạn này nối chuỗi (`wrong_text_args.js`):

```js
const [a, b] = ["3", "4"]; // what process.argv.slice(2) gives for: 3 4
console.log(a + b);
```

Kết quả:

```text
34
```

Vì sao: mọi đối số là chuỗi. Cách sửa: `Number(a) + Number(b)`.

## 3. Chạy sai thư mục

Sai: gõ `node app.js` khi đang ở thư mục khác.

```
Error: Cannot find module '/home/lan/app.js'
```

Vì sao: đường dẫn tính từ thư mục đang đứng. Cách sửa: `cd` tới thư mục đó, hoặc ghi đủ đường dẫn.

# Tóm tắt

- JavaScript là ngôn ngữ; Node.js là nơi chạy nó ngoài trình duyệt, có thêm file và mạng.
- Dùng bản LTS; `node file.js`, `node --watch file.js`, REPL.
- Đối số ở `process.argv.slice(2)`, luôn là chuỗi.
- Mã thoát 0 là tốt; thất bại thì `process.exitCode = 1` và `console.error`.

Bài tiếp theo: `002-npm-package-json` — quản lý thư viện của dự án.
