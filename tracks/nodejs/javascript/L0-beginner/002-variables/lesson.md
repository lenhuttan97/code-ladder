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

Chỉ viết `let` một lần, lúc tạo biến. Những lần sau viết `age = 21;`, không có `let`. Mỗi lần gán lại sẽ **ghi đè** (overwrite): giá trị cũ mất, giá trị mới thay vào. Vì vậy `age = age + 1` chạy được: Node.js đọc giá trị cũ của `age` (20), cộng 1 thành 21, rồi gán 21 lại cho `age`. Dấu `=` không phải "bằng nhau" trong toán học; nó là mệnh lệnh "đặt giá trị bên phải vào tên bên trái".

Biến `let` nhận được cả giá trị khác loại: đang giữ số `5` vẫn gán được chữ `"năm"`. JavaScript cho phép, nhưng code như vậy khó đọc nên hãy tránh.

## 2. `const` cho giá trị không đổi

Từ khóa `const` (viết tắt của constant) khai báo biến mà giá trị **không được thay đổi sau khi gán**:

```js
const birthYear = 2006;
console.log("Năm sinh:", birthYear);
```

Kết quả: `Năm sinh: 2006`.

Nếu cố gán lại `birthYear = 2007`, Node.js báo `TypeError: Assignment to constant variable.`. 

Cách chọn: viết `const` trước. Khi thấy mình cần gán lại (ví dụ biến đếm, tổng cộng dồn), đổi nó thành `let`. Người đọc thấy `const` là biết ngay giá trị này không bị thay ở dòng nào phía dưới. Trong các bài sau, nhiều ví dụ ngắn dùng `let` để bạn tiện đổi giá trị khi thử.

## 3. Quy tắc đặt tên biến

Tên biến có thể chứa chữ cái, chữ số, dấu `$` và `_`, nhưng **không được bắt đầu bằng chữ số**; không được trùng với từ khóa của JavaScript như `let`, `const`, `if`, `for`. Tên biến phân biệt hoa thường: `name`, `Name`, `NAME` là ba biến khác nhau.

Quy ước của cộng đồng JavaScript là viết `camelCase`: chữ cái đầu viết thường, từ sau viết hoa đầu, không dấu, không khoảng trắng: `petName`, `totalPrice`, `birthYear`. Hãy đặt tên mô tả nội dung: `price` dễ đọc hơn `x`.

Tránh dùng `var`: `var` là cách khai báo của JavaScript trước năm 2015, có đặc điểm gây nhầm lẫn (ví dụ khai báo lại không báo lỗi, phạm vi lạ). Học JavaScript hiện đại thì dùng `let` và `const`, không dùng `var`.

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `variables.js`

```js
let name = "Lan";
const age = 20;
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

- `name` dùng `let` vì dòng thứ ba gán lại nó. `age` không bị gán lại nên dùng `const`.
- Dòng `name = "Minh"` ghi đè giá trị cũ `"Lan"` bằng `"Minh"`.
- `console.log` với nhiều giá trị cách nhau bằng dấu phẩy tự chèn một dấu cách giữa các giá trị.
- `birthYear` cũng là `const`: năm sinh không đổi.

## Cùng làm (We Do): `we_do_swap.js`

Yêu cầu: viết chương trình có hai biến `left = "trái"`, `right = "phải"`, in ra trước khi đổi chỗ, đổi giá trị hai biến cho nhau, rồi in ra sau khi đổi chỗ. Kết quả cần đạt: `Trước: trái phải` rồi `Sau: phải trái`. Chép khung dưới đây, điền các chỗ `____`, rồi chạy `node we_do_swap.js`. Gợi ý: sau dòng `left = right`, giá trị cũ của `left` còn nằm ở đâu?

```js
let left = "trái";
let right = "phải";
console.log("Trước:", left, right);
const temp = ____;
left = right;
right = ____;
console.log("Sau:", left, right);
```

Đáp án (`we_do_swap.js`):

```js
let left = "trái";
let right = "phải";
console.log("Trước:", left, right);
const temp = left;
left = right;
right = temp;
console.log("Sau:", left, right);
```

Kết quả:

```text
Trước: trái phải
Sau: phải trái
```

`temp` giữ giá trị cũ của `left` trước khi `left` bị ghi đè. Thử thay `right = temp` bằng `right = left`: cả hai biến đều thành `phải`, vì chữ `trái` đã mất.

## Tự làm (You Do)

Làm lần lượt từ gần ví dụ mẫu đến khác đi. Đáp án nằm trong các file cùng tên; `run.sh` chạy và kiểm tra cả ba.

1. **`you_do_1.js`** — tạo hai biến `petName` và `petAge` cho một con thú cưng, in chúng với nhãn. Kết quả mong đợi: `Tên thú cưng: Miu` rồi `Tuổi: 2`.

2. **`you_do_2.js`** — tạo hai biến `city` và `country`, in chúng cách nhau bằng dấu cách, rồi in lại có dấu phẩy ở giữa. Gợi ý: dấu `+` nối các chuỗi lại, ví dụ `"a" + ", " + "b"`. Kết quả mong đợi: `Hà Nội Việt Nam` rồi `Hà Nội, Việt Nam`.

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

Vì sao: mỗi tên chỉ được khai báo một lần trong cùng một khối code, với cả `const` lẫn `let`. Cách sửa: đặt tên khác cho biến thứ hai. Nếu ý bạn là đổi giá trị, khai báo `let x = 1;` rồi viết `x = 2;`.

## 2. Gán lại `const`

Sai (`broken_const_reassign.js`):

```js
const score = 100;
score = 101;
```

Lỗi thật:

```text
TypeError: Assignment to constant variable.
```

Vì sao: `const` không cho gán lại giá trị sau khi đã khai báo, còn `score = 101` thực chất là gán lại. Cách sửa: dùng `let` nếu cần thay đổi giá trị.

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

Vì sao: file có khai báo `y`, nhưng dòng khai báo chưa chạy tới nên `y` chưa dùng được. Khoảng từ đầu khối code tới dòng khai báo gọi là *temporal dead zone*. Cách sửa: khai báo `let y = 5;` trước khi dùng `console.log(y)`.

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

- `let` khai báo biến gán lại được; `const` thì không, gán lại báo `TypeError`. Viết `const` trước, đổi sang `let` khi cần gán lại.
- Khai báo hai lần cùng một tên báo `SyntaxError`.
- Tên biến không bắt đầu bằng chữ số, không trùng từ khóa, phân biệt hoa thường; quy ước `camelCase` như `petName`, `birthYear`.
- Tránh `var` (cách cũ, gây nhầm lẫn); dùng `let` và `const`.
- Dùng biến trước khi khai báo gây `ReferenceError`; tên sai luật gây `SyntaxError`.

Bài tiếp theo: `003-data-types` — mỗi giá trị có một kiểu (`string`, `number`, `boolean`, `null`, `undefined`) và cách dùng `typeof`.
