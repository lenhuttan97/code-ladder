---
title: "Hàm"
track: nodejs/javascript
level: L0
prereqs:
  - tracks/nodejs/javascript/L0-beginner/008-loops
status: verified
scene3d: null
sources:
  - https://javascript.info/function-basics  # khai báo, gọi hàm, tham số, trả về
  - https://javascript.info/arrow-functions-basics  # hàm mũi tên
  - https://eloquentjavascript.net/  # Eloquent JavaScript 3rd ed., ch. 3, hàm
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Khai báo hàm bằng `function` và gọi hàm với đối số.
- Viết hàm có tham số và dùng `return` để trả về giá trị.
- Dùng tham số mặc định trong khai báo hàm.
- Viết hàm ngắn gọn bằng hàm mũi tên (arrow function).

# Giải thích

Ở bài 008 bạn đã học vòng lặp. Vòng lặp lặp lại code tại một chỗ; **hàm** (function) gói một đoạn code lại, đặt tên, để gọi ở nhiều chỗ khác nhau. Sửa một lần trong hàm là mọi chỗ gọi đều đổi theo.

**Tham số** là tên trong khai báo hàm (`name` trong `function greet(name)`); **đối số** là giá trị truyền khi gọi (`"Lan"` trong `greet("Lan")`).

## 1. Khai báo và gọi hàm

`function functionName(params) { ... }` khai báo hàm. Để dùng, gọi `functionName(args)`. Mọi hàm chỉ chạy khi được gọi.

```js
function greet(name) {
  console.log("Xin chào, " + name);
}
```

## 2. Tham số và giá trị trả về

Hàm nhận tham số, xử lý, rồi dùng `return` để trả về kết quả. Không có `return` thì trả về `undefined`. `return` khác `console.log`: `return` đưa giá trị cho chỗ gọi dùng tiếp, `console.log` chỉ in ra màn hình.

```js
function add(a, b) {
  return a + b;
}
```

## 3. Tham số mặc định

Có thể gán giá trị mặc định cho tham số: `function functionName(a = defaultValue)`. Khi gọi không truyền đối số, giá trị mặc định được dùng.

```js
function greetDefault(name = "bạn") {
  console.log("Xin chào, " + name);
}
```

## 4. Hàm mũi tên (arrow function)

Viết ngắn gọn hơn: `(param) => expression`. Không có ngoặc nhọn `{ }` thì giá trị của biểu thức được trả về luôn; có `{ }` thì phải tự viết `return`.

```js
const multiply = (a, b) => a * b;
const divide = (a, b) => { return a / b; };
```

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất
cả.

## Ví dụ mẫu (I Do): `functions.js`

```js
function greet(name) {
  console.log("Xin chào, " + name);
}
greet("Lan");

function add(a, b) {
  return a + b;
}
console.log(add(2, 3));

function textLength(s) {
  return s.length;
}
console.log(textLength("tôi yêu javascript"));

function greetDefault(name = "bạn") {
  console.log("Xin chào, " + name);
}
greetDefault();
greetDefault("Lan");

const multiply = (a, b) => a * b;
console.log(multiply(3, 4));

const shout = (sentence) => sentence.toUpperCase();
console.log(shout("toi"));

console.log(add);
```

Kết quả:

```text
Xin chào, Lan
5
18
Xin chào, bạn
Xin chào, Lan
12
TOI
[Function: add]
```

Vì sao viết thế này?

- `greet("Lan")` gọi hàm `greet` với đối số `"Lan"`, in "Xin chào, Lan".
- `add(2, 3)` trả về `5`; `textLength("tôi yêu javascript")` trả về `18`, tính cả hai dấu cách.
- `greetDefault()` dùng giá trị mặc định `"bạn"`; `greetDefault("Lan")` dùng `"Lan"`.
- `multiply(3, 4)` trả về `12`; `shout("toi")` dùng `toUpperCase()` trả về `"TOI"`.
- `console.log(add)` không có `()` nên hàm không chạy; màn hình in ra chính cái hàm.

## Cùng làm (We Do): `we_do_functions.js`

Yêu cầu: viết hàm `rectangleArea(width, length)` trả về diện tích, rồi gọi
với `width = 4`, `length = 6` và in kết quả. Viết thêm bản hàm mũi tên `perimeter` trả
về chu vi. Kết quả cần đạt: `24`, `20`. Chép khung dưới đây, điền các chỗ
`____`, rồi chạy `node we_do_functions.js`. Gợi ý: nếu màn hình in `undefined`
thì hàm đang thiếu từ khóa nào?

```js
function rectangleArea(width, length) {
  ____ width * length;
}
console.log(rectangleArea(____, ____));

const perimeter = (width, length) ____ (width + length) * 2;
console.log(perimeter(4, 6));
```

Đáp án (`we_do_functions.js`):

```js
function rectangleArea(width, length) {
  return width * length;
}
console.log(rectangleArea(4, 6));

const perimeter = (width, length) => (width + length) * 2;
console.log(perimeter(4, 6));
```

Kết quả:

```text
24
20
```

`perimeter` không có `{ }` nên không cần `return`. Thử thêm `{ }` quanh biểu thức mà
không thêm `return`: kết quả thành `undefined`.

## Tự làm (You Do)

1. **`you_do_1.js`** — viết hàm `divide(a, b)` trả về `a / b`, gọi với `10, 2`,
   in kết quả. Kết quả: `5`.

2. **`you_do_2.js`** — viết hàm `toUpper(text)` trả về chuỗi viết hoa bằng
   `toUpperCase()`, gọi với `"toi"` và in. Kết quả: `TOI`.

3. **`you_do_3.js`** — viết hàm mũi tên `salary = () => 100`, gọi và in. Kết
   quả: `100`.

4. **`you_do_4.js`** — viết hàm `greetGuest` có tham số `name`, mặc định là
   `"khách"`, in lời chào. Gọi một lần không truyền gì, một lần truyền `"Lan"`. Kết quả: `Xin chào, khách`
   và `Xin chào, Lan`.

Đáp án các bài này nằm trong `code/` và được `run.sh` kiểm tra.

# Lỗi hay gặp

Mỗi lỗi/hiểu lầm dưới đây có file `broken_*.js` trong `code/`; `run.sh` chạy
và kiểm tra kết quả.

## 1. Gọi hàm mũi tên trước khi khai báo

Sai (`broken_arrow_tdz.js`):

```js
console.log(greet("Lan"));
function greet(name) {
  return "Chào " + name;
}

console.log(sum(2, 3));
const sum = (a, b) => a + b;
```

Lỗi thật (dòng đầu vẫn in được `Chào Lan`):

```text
ReferenceError: Cannot access 'sum' before initialization
```

Vì sao: JavaScript chuẩn bị sẵn các hàm khai báo bằng `function` trước khi chạy file, nên gọi `greet` ở phía trên vẫn được. `sum` là một biến `const`, theo đúng luật ở bài 002: chưa chạy tới dòng khai báo thì chưa dùng được. Cách sửa: khai báo hàm trước, gọi sau.

## 2. Hàm không có return

Sai (`broken_no_return.js`):

```js
function multiply(a, b) {
  a * b;
}
console.log(multiply(3, 4));
```

Kết quả thật:

```text
undefined
```

Vì sao: hàm không có `return`, trả về `undefined`. Phép nhân vẫn được tính nhưng kết quả bị bỏ đi. Cách sửa: `return a * b;`.

## 3. Quên ngoặc khi gọi hàm

Sai (`broken_forgot_parens.js`):

```js
function add(a, b) {
  return a + b;
}
console.log(add);
```

Kết quả thật:

```text
[Function: add]
```

Vì sao: `add` không có `()` chỉ là tên của hàm, hàm chưa chạy. Cách sửa: `console.log(add(2, 3));`, in `5`.

# Tóm tắt

- `function name(params) { ... }` khai báo hàm, gọi bằng `name(args)`; tham số là tên lúc khai báo, đối số là giá trị lúc gọi.
- `return` trả về kết quả; không có `return` trả về `undefined`.
- Tham số mặc định được dùng khi gọi không truyền đối số.
- Hàm mũi tên `(a, b) => a * b` viết ngắn gọn; dùng `{ }` thì phải tự viết `return`; phải khai báo trước khi gọi.
- Phải có `()` thì hàm mới chạy.

Bài tiếp theo: `010-project-calculator` — máy tính dòng lệnh.
