---
title: "Chào JavaScript"
track: nodejs/javascript
level: L0
prereqs: []
status: verified
scene3d: null
sources:
  - https://javascript.info/hello-world  # chạy script bằng `node my.js`
  - https://eloquentjavascript.net/  # Eloquent JavaScript 3rd ed., ch. 2 Program Structure, console.log (p. 26)
  - https://nodejs.org/dist/index.json  # Node.js LTS danh sách phiên bản (kiểm tra v26.15.1 là LTS); máy học chạy v22.24.0
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Kiểm tra Node.js đã cài bằng `node --version`.
- Viết file `.js` chứa lệnh `console.log(...)` và chạy bằng `node ten_file.js`.
- Giải thích Node.js chạy file JavaScript từ trên xuống dưới, mỗi lệnh một dòng.
- Đọc ba lỗi đầu tiên (`ReferenceError`, `SyntaxError`, `TypeError`) và sửa để chạy được.

# Giải thích

Đây là bài đầu tiên của track `nodejs/javascript`. Chưa cần kiến thức trước.
Ta bắt đầu từ việc làm sao cho JavaScript chạy được trên máy, rồi chạy chương
trình nhỏ nhất. Mọi bài sau đều cần chạy file `.js`, nên bài này là nền tảng.

## 1. Node.js là gì

**Node.js** (viết tắt Node) là một chương trình cho phép chạy JavaScript
ngoài trình duyệt web. Thay vì chỉ chạy trong trình duyệt, JavaScript giờ chạy
được trực tiếp trên máy tính, giống Python hay Java. Node.js dùng engine V8
của Chrome để hiểu và chạy code JavaScript.

Trang chủ https://nodejs.org/ ghi bản LTS (hỗ trợ dài hạn) hiện tại là
Node.js v26.15.1 (xem chi tiết tại https://nodejs.org/dist/index.json).
Máy dùng để học trong repo này cài **Node.js v22.24.0**; cả hai đều là bản LTS
và code trong bài chạy được trên cả hai. Lưu ý: track `nodejs/javascript` chỉ
dạy ngôn ngữ JavaScript; phần runtime (`fs`, stream, HTTP...) nằm ở
`nodejs/core`.

Mở terminal và gõ:

```bash
node --version
```

Kết quả dạng `v22.24.0` nghĩa là đã cài xong. Nếu báo "command not found",
Node.js chưa có trong PATH; cài lại từ https://nodejs.org/ hoặc dùng trình
quản lý gói của hệ điều hành.

## 2. Chạy chương trình JavaScript đầu tiên

JavaScript được viết vào file văn bản có đuôi `.js`. Chạy file bằng lệnh
`node ten_file.js`. Node.js đọc file từ trên xuống dưới, chạy từng lệnh một,
xong lệnh này mới sang lệnh kế tiếp.

`console.log("...")` in chuỗi nằm trong dấu nháy ra màn hình (console).
Đây là cách hiển thị kết quả khi chạy JavaScript bằng Node.js. Trong trình
duyệt web có thể dùng `alert(...)`, nhưng `alert` không tồn tại trong Node.js —
chạy file `.js` bằng `node` thì phải dùng `console.log`.

Dấu `;` ở cuối dòng không bắt buộc; xuống dòng là hết câu lệnh (nhưng viết dấu
`;` cũng được và không gây lỗi).

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất
cả.

## Ví dụ mẫu (I Do): `hello.js`

```js
console.log("Chào JavaScript!");
console.log("Tôi chạy chương trình đầu tiên bằng Node.js.");
```

Kết quả:

```text
Chào JavaScript!
Tôi chạy chương trình đầu tiên bằng Node.js.
```

Vì sao viết thế này?

- Hai lệnh `console.log()` chạy lần lượt từ trên xuống, mỗi lệnh in một dòng.
- Chữ trong dấu nháy kép là chuỗi; dấu nháy không được in ra.

## Cùng làm (We Do): `we_do_name_card.js`

Yêu cầu: in một tấm danh thiếp ba dòng đúng như sau:

```text
=== DANH THIẾP ===
Tên: Lan
Lớp: JavaScript L0
```

Gợi ý: mỗi dòng là một lệnh `console.log()` với chuỗi trong dấu nháy kép. Dòng
đầu đã cho sẵn; hãy tự viết hai dòng còn lại vào file trước khi xem đáp án.

```js
console.log("=== DANH THIẾP ===");
console.log(____);   // BẠN ĐIỀN 1: dòng "Tên: Lan"
console.log(____);   // BẠN ĐIỀN 2: dòng "Lớp: JavaScript L0"
```

Đáp án (`we_do_name_card.js`):

```js
console.log("=== DANH THIẾP ===");
console.log("Tên: Lan");
console.log("Lớp: JavaScript L0");
```

Kết quả:

```text
=== DANH THIẾP ===
Tên: Lan
Lớp: JavaScript L0
```

Điểm cần nhớ: ba lệnh `console.log()` chạy lần lượt từ trên xuống, mỗi lệnh
in một dòng. Thiếu dấu nháy hay gõ sai tên hàm làm kết quả sai ngay.

## Tự làm (You Do)

Làm lần lượt từ gần ví dụ mẫu đến khác đi. Đáp án nằm trong các file cùng
tên; `run.sh` chạy và kiểm tra cả ba.

1. **`you_do_1.js`** — viết hai dòng `console.log()` giới thiệu tên và việc
   đang học JavaScript. Kết quả mong đợi: `Mình tên là Lan.` rồi
   `Mình đang học lập trình JavaScript.`.

2. **`you_do_2.js`** — in ba dòng `Dòng 1`, `Dòng 2`, `Dòng 3` bằng ba lệnh
   `console.log()` riêng. Kết quả mong đợi: ba dòng đó, mỗi dòng một số.

3. **`you_do_3.js`** — in ba dòng `Bắt đầu`, `Node.js chạy file .js từ trên
   xuống dưới`, `Kết thúc` theo đúng thứ tự. Kết quả mong đợi: ba dòng đó
   theo thứ tự vừa nêu.

# Lỗi hay gặp

Ba đoạn dưới đây là lỗi thật của người mới học. Mỗi đoạn có file
`broken_*.js` trong `code/`; `run.sh` chạy và kiểm tra rằng nó báo đúng
thông báo lỗi.

## 1. Gõ sai tên hàm `console.log`

Sai (`broken_typo.js`):

```js
console.lag("Xin chào");
```

Lỗi thật:

```text
TypeError: console.lag is not a function
```

Vì sao: `console` có sẵn trong Node.js nhưng không có hàm tên `lag`. Tên
phải viết đúng từng chữ. Cách sửa: `console.log("Xin chào");`.

## 2. Thiếu dấu nháy đóng

Sai (`broken_missing_quote.js`):

```js
console.log("Xin chào)
```

Lỗi thật:

```text
SyntaxError: Invalid or unexpected token
```

Vì sao: chuỗi mở bằng `"` nhưng không có `"` đóng, nên Node.js không biết
chuỗi kết thúc ở đâu. Cách sửa: thêm dấu nháy đóng:
`console.log("Xin chào");`.

## 3. Dùng `alert` trong Node.js

Sai (`broken_alert.js`):

```js
alert("Xin chào");
```

Lỗi thật:

```text
ReferenceError: alert is not defined
```

Vì sao: `alert` chỉ có trong trình duyệt web, không có trong Node.js. Cách
sửa: đổi thành `console.log("Xin chào");`.

# Tóm tắt

- Node.js cho phép chạy JavaScript ngoài trình duyệt; kiểm tra bằng
  `node --version` (máy học dùng v22.24.0, bản LTS hiện tại v26.15.1).
- Viết code vào file `.js`, chạy bằng `node ten_file.js`; Node.js chạy từ trên
  xuống dưới.
- `console.log("...")` in chuỗi ra màn hình; `alert` chỉ dùng trong trình
  duyệt, không dùng trong Node.js.
- Đọc `TypeError`, `SyntaxError`, `ReferenceError`: chúng chỉ dòng và chỗ sai
  để sửa.

Bài tiếp theo: `002-variables` — dùng `let` và `const` để nhớ giá trị và đặt
ràng buộc khi nào dùng từng loại.
