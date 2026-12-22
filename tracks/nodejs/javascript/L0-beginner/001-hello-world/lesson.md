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
  - https://nodejs.org/en/download  # cách cài trên từng hệ điều hành
  - https://nodejs.org/dist/index.json  # danh sách phiên bản; v26.15.1 (17/12/2026) là bản LTS mới nhất
  - https://github.com/nodejs/Release  # lịch hỗ trợ: v22 hết hỗ trợ ngày 30/4/2027
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Cài Node.js và kiểm tra bằng `node --version`.
- Viết file `.js` chứa lệnh `console.log(...)` và chạy bằng `node ten_file.js`.
- Giải thích thứ tự Node.js chạy các lệnh trong một file.
- Đọc ba lỗi đầu tiên (`ReferenceError`, `SyntaxError`, `TypeError`) và sửa để chạy được.

# Giải thích

Đây là bài đầu tiên của track `nodejs/javascript`. Chưa cần kiến thức trước.
Ta bắt đầu từ việc làm sao cho JavaScript chạy được trên máy, rồi chạy chương
trình nhỏ nhất. Mọi bài sau đều cần chạy file `.js`, nên bài này là nền tảng.

## 1. Node.js là gì

**Node.js** (viết tắt Node) là một chương trình cho phép chạy JavaScript
ngoài trình duyệt web. JavaScript là ngôn ngữ; Node.js là nơi chạy ngôn ngữ đó
trên máy tính của bạn. Bên trong Node.js là V8, bộ máy đọc và chạy JavaScript,
cũng là bộ máy của trình duyệt Chrome.

Track này chỉ dạy ngôn ngữ JavaScript. Những việc riêng của Node.js như đọc
file hay tạo server nằm ở track `nodejs/core`.

## 2. Cài Node.js

1. Mở https://nodejs.org/en/download, chọn hệ điều hành của bạn.
2. Chọn bản có chữ **LTS** (Long Term Support, bản được sửa lỗi trong thời gian
   dài). Tháng 12/2026, bản LTS mới nhất là v26.15.1.
3. Cài xong, mở một cửa sổ terminal **mới** rồi kiểm tra.

Kết quả trong khóa này được chạy trên v22.24.0, một bản LTS cũ hơn. Các bài L0
chỉ dùng phần cơ bản của ngôn ngữ nên bạn cứ cài bản LTS mới.

Lệnh kiểm tra:

```bash
node --version
```

Kết quả dạng `v26.15.1` nghĩa là đã cài xong. Nếu máy báo không tìm thấy lệnh
`node` (`command not found` hoặc `not recognized`), hãy đóng terminal, mở lại và
thử lần nữa trước khi cài lại.

## 3. Chạy chương trình JavaScript đầu tiên

JavaScript được viết vào file văn bản có đuôi `.js`. Chạy file bằng lệnh
`node ten_file.js`. Node.js đọc file từ trên xuống dưới, chạy từng lệnh một,
xong lệnh này mới sang lệnh kế tiếp.

`console.log("...")` in chuỗi nằm trong dấu nháy ra màn hình (console).
Đây là cách hiển thị kết quả khi chạy JavaScript bằng Node.js. Trong trình
duyệt web có thể dùng `alert(...)`, nhưng Node.js không có `alert`.

Dấu `;` đánh dấu hết một câu lệnh. Khi bạn quên, JavaScript thường tự hiểu chỗ
xuống dòng là hết câu, nhưng có vài trường hợp nó đoán sai. Khóa này luôn viết
`;`.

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

Gợi ý: nhìn dòng đầu xem chữ cần in được đặt trong cặp dấu gì. Chép khung dưới
đây, điền các chỗ `____`, rồi chạy trước khi xem đáp án.

```js
console.log("=== DANH THIẾP ===");
console.log(____);
____(____);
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

Thử đổi chỗ hai dòng cuối rồi chạy lại: thứ tự in đổi theo thứ tự lệnh.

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

- Node.js chạy JavaScript ngoài trình duyệt; cài bản LTS, kiểm tra bằng
  `node --version`.
- Viết code vào file `.js`, chạy bằng `node ten_file.js`; Node.js chạy từ trên
  xuống dưới.
- `console.log("...")` in chuỗi ra màn hình; `alert` chỉ dùng trong trình
  duyệt, không dùng trong Node.js.
- Thông báo lỗi có tên lỗi (`TypeError`, `SyntaxError`, `ReferenceError`) và số
  dòng; đọc hai thứ đó trước khi sửa.

Bài tiếp theo: `002-variables` — dùng `let` và `const` để nhớ giá trị.
