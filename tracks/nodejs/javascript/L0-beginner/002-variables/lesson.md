---
title: "Biến let và const"
track: nodejs/javascript
level: L0
prereqs:
  - tracks/nodejs/javascript/L0-beginner/001-hello-world
status: verified
scene3d: null
sources:
  - https://javascript.info/variables  # let, const, var, đặt tên biến
  - https://eloquentjavascript.net/  # Eloquent JavaScript 3rd ed., ch. 2 Program Structure, bindings (pp. 22–25)
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let  # let, phạm vi khối
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const  # const, giá trị không đổi
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Khai báo biến bằng `let` và `const`, gán giá trị, đọc giá trị và gán lại giá trị mới cho biến `let`.
- Giải thích khi nào dùng `const` (giá trị không đổi) so với `let` (giá trị có thể đổi), và tại sao tránh dùng `var`.
- Đặt tên biến hợp lệ theo quy tắc và quy ước `camelCase`, giải thích tên biến phân biệt chữ hoa chữ thường.
- Giải thích lỗi khi gán lại biến `const` (`TypeError`) và khi dùng biến trước khi khai báo (`ReferenceError`).

# Giải thích

Ở bài 001, bạn đã chạy được file `.js` bằng `node ten_file.js` và in ra màn hình bằng `console.log()`. Bài này thêm **biến** để chương trình nhớ giá trị và dùng lại nhiều lần, thay vì viết lại chuỗi ở mỗi lệnh.

Ví dụ bạn cần in tên mình ba lần. Nếu viết chuỗi `"Lan"` ba lần, lúc đổi tên thành `"Minh"` bạn phải sửa cả ba chỗ. Biến cho phép viết `name = "Lan"` một lần rồi dùng `name` ở cả ba chỗ; chỉ cần sửa một dòng khi đổi tên.

## 1. Biến và phép gán với `let`

**Biến** (variable) là một cái tên để nhớ một giá trị. Từ khóa `let` khai báo biến, dấu `=` gán giá trị:

```js
let age = 20;
console.log(age);
```

Kết quả: `20`.

Phép gán tạo biến ngay lần đầu nếu biến chưa có. Gán lần sau thì **ghi đè** (overwrite): giá trị cũ bị quên, giá trị mới thay vào. Vì vậy `age = age + 1` chạy được: Node.js đọc giá trị cũ của `age` (20), cộng 1 thành 21, rồi gán 21 lại cho `age`. Dấu `=` không phải "bằng nhau" trong toán học; nó là mệnh lệnh "đặt giá trị bên phải vào tên bên trái".

Biến `let` đổi được giá trị mọi lúc. Ví dụ `x = 5` rồi `x = "năm"` là hợp lý: tên `x` chỉ trỏ sang giá trị khác (JavaScript cho phép biến đổi kiểu, khác Java).

## 2. `const` cho giá trị không đổi

Từ khóa `const` (viết tắt của constant) khai báo biến mà giá trị **không được thay đổi sau khi gán**:

```js
const birthYear = 2006;
console.log("Năm sinh:", birthYear);
```

Kết quả: `Năm sinh: 2006`.

Nếu cố gán lại `birthYear = 2007`, Node.js báo `TypeError: Assignment to constant variable.`. Dùng `const` khi giá trị thực sự không đổi trong suốt chương trình (ví dụ năm sinh, hằng số); dùng `let` khi giá trị sẽ được cập nhật (ví dụ tuổi, tổng cộng dồn).

## 3. Quy tắc đặt tên biến

Tên biến có thể chứa chữ cái, chữ số, dấu `$` và `_`, nhưng **không được bắt đầu bằng chữ số**; không được trùng với từ khóa của JavaScript như `let`, `const`, `if`, `for`. Tên biến phân biệt hoa thường: `name`, `Name`, `NAME` là ba biến khác nhau.

Quy ước của cộng đồng JavaScript là viết `camelCase`: chữ cái đầu viết thường, từ sau viết hoa đầu, không dấu, không khoảng trắng: `petName`, `totalPrice`, `birthYear`. Hãy đặt tên mô tả nội dung: `price` dễ đọc hơn `x`.

Tránh dùng `var`: `var` là cách khai báo của JavaScript trước năm 2015, có đặc điểm gây nhầm lẫn (ví dụ khai báo lại không báo lỗi, phạm vi lạ). Học JavaScript hiện đại thì dùng `let` và `const`, không dùng `var`.

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `variables.js`

```js
let name = "Lan";
let age = 20;
name = "Minh";
console.log("Tên:", name, "tuổi:", age);
const birthYear = 2006;
console.log("Năm sinh:", birthYear);
```

Kết quả:

```text
Tên: Minh tuổi: 20
Năm sinh: 2006
```

Vì sao viết thế này?

- `let name` và `let age` tạo hai biến để giữ dữ liệu, thay vì viết lại chuỗi.
- Dòng `name = "Minh"` ghi đè giá trị cũ `"Lan"` bằng `"Minh"`.
- `console.log` với nhiều giá trị cách nhau bằng dấu phẩy tự chèn một dấu cách giữa các giá trị.
- `const birthYear` không đổi sau khi gán; dùng để lưu năm sinh.

## Cùng làm (We Do): `we_do_swap.js`

Yêu cầu: viết chương trình có hai biến `left = "trái"`, `right = "phải"`, in ra trước khi đổi chỗ, đổi giá trị hai biến cho nhau, rồi in ra sau khi đổi chỗ. Kết quả cần đạt: `Trước: trái phải` rồi `Sau: phải trái`. Điền vào hai chỗ trống dưới đây, rồi chạy `node we_do_swap.js`. Gợi ý: nếu gán thẳng `left = right` thì giá trị cũ của `left` mất trước khi kịp chép sang `right`. Hãy dùng một biến tạm để giữ `left` lại.

```js
let left = "trái";
let right = "phải";
console.log("Trước:", left, right);
let tam = left;
left = ____;      // BẠN ĐIỀN 1: gán giá trị bên phải
right = ____;     // BẠN ĐIỀN 2: gán giá trị cũ về bên phải
console.log("Sau:", left, right);
```

Đáp án (`we_do_swap.js`):

```js
let left = "trái";
let right = "phải";
console.log("Trước:", left, right);
let tam = left;
left = right;
right = tam;
console.log("Sau:", left, right);
```

Kết quả:

```text
Trước: trái phải
Sau: phải trái
```

Thứ tự ba dòng rất quan trọng: `tam = left` giữ giá trị cũ, `left = right` gán giá trị bên phải, rồi `right = tam` trả giá trị cũ về bên phải. Thử bỏ dòng `tam = left` để thấy kết quả sai.

## Tự làm (You Do)

Làm lần lượt từ gần ví dụ mẫu đến khác đi. Đáp án nằm trong các file cùng tên; `run.sh` chạy và kiểm tra cả ba.

1. **`you_do_1.js`** — tạo hai biến `petName` và `petAge` cho một con thú cưng, in chúng với nhãn. Kết quả mong đợi: `Tên thú cưng: Miu` rồi `Tuổi: 2`.

2. **`you_do_2.js`** — tạo hai biến `city` và `country`, in chúng trên một dòng bằng một lệnh `console.log()`, rồi in lại cách khác với dấu phẩy. Kết quả mong đợi: `Hà Nội Việt Nam` rồi `Hà Nội, Việt Nam`.

3. **`you_do_3.js`** — tạo hai biến `price = 15000`, `quantity = 4`, in `Giá: 15000 đồng` rồi `Số lượng: 4`.

# Lỗi hay gặp

Mỗi lỗi dưới đây có file `broken_*.js` trong `code/`; `run.sh` kiểm tra rằng chúng báo đúng lỗi.

## 1. Khai báo lại `const`

Sai (`broken_const_redeclare.js`):

```js
const x = 1;
const x = 2;
```

Lỗi thật:

```text
SyntaxError: Identifier 'x' has already been declared
```

Vì sao: `const` không được khai báo lại cùng tên trong cùng phạm vi. Cách sửa: dùng `let` nếu cần gán lại, hoặc dùng tên khác cho biến thứ hai.

## 2. Gán lại `const`

Sai (`broken_const_reassign.js`):

```js
const diem = 100;
diem = 101;
```

Lỗi thật:

```text
TypeError: Assignment to constant variable.
```

Vì sao: `const` không cho gán lại giá trị sau khi đã khai báo, còn `diem = 101` thực chất là gán lại. Cách sửa: dùng `let` nếu cần thay đổi giá trị.

## 3. Dùng biến trước khi khai báo

Sai (`broken_tdz.js`):

```js
console.log(y);
let y = 5;
```

Lỗi thật:

```text
ReferenceError: Cannot access 'y' before initialization
```

Vì sao: `let` tạo khoảng thời gian chết (temporal dead zone) từ đầu phạm vi đến dòng khai báo; dùng `y` ở đó báo lỗi. Cách sửa: khai báo `let y = 5;` trước khi dùng `console.log(y)`.

## 4. Tên biến bắt đầu bằng chữ số

Sai (`broken_bad_name.js`):

```js
let 2nd = 5;
```

Lỗi thật:

```text
SyntaxError: Invalid or unexpected token
```

Vì sao: tên biến không được bắt đầu bằng chữ số. Cách sửa: đổi thành `let second = 5;` và sửa cả chỗ dùng.

# Tóm tắt

- `let` khai báo biến có thể gán lại giá trị; `const` khai báo biến giá trị không đổi, gán lại báo `TypeError`, khai báo lại báo `SyntaxError`.
- Tên biến không bắt đầu bằng chữ số, không trùng từ khóa, phân biệt hoa thường; quy ước `camelCase` như `petName`, `birthYear`.
- Tránh `var` (cách cũ, gây nhầm lẫn); dùng `let` và `const`.
- Dùng biến trước khi khai báo gây `ReferenceError`; tên sai luật gây `SyntaxError`.

Bài tiếp theo: `003-data-types` — mỗi giá trị có một kiểu (`string`, `number`, `boolean`, `null`, `undefined`) và cách dùng `typeof`.
