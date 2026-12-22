---
title: "Kiểu dữ liệu"
track: nodejs/javascript
level: L0
prereqs:
  - tracks/nodejs/javascript/L0-beginner/002-variables
status: verified
scene3d: null
sources:
  - https://javascript.info/types  # string, number, boolean, null, undefined, typeof
  - https://eloquentjavascript.net/  # Eloquent JavaScript 3rd ed., ch. 1 Values, Types, and Operators (pp. 10–18)
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Data_structures  # các kiểu dữ liệu JS
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof  # toán tử typeof
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Phân biệt năm kiểu cơ bản: `string`, `number`, `boolean`, `null`, `undefined`.
- Dùng toán tử `typeof` để kiểm tra kiểu của một giá trị và giải thích kết quả.
- Giải thích đặc điểm của từng kiểu: chuỗi dùng nháy, số nguyên và số thập phân chung một kiểu, boolean chỉ `true`/`false`, `null` và `undefined` đều biểu thị "không có giá trị".
- Đoán đúng `typeof null` và `typeof NaN`, và nêu cách kiểm tra `null`.

# Giải thích

Ở bài 002, bạn đã dùng `let` và `const` để nhớ giá trị. Nhưng mọi giá trị trong JavaScript đều có một **kiểu** (type), và kiểu quyết định giá trị đó được dùng làm gì. Biết kiểu giúp bạn không gọi sai hàm hay so sánh sai cách.

JavaScript là ngôn ngữ **động kiểu** (dynamically typed): một biến có thể lưu chuỗi lúc này, số lúc khác. Kiểu gắn với giá trị, không gắn cứng với tên biến.

## 1. Năm kiểu cơ bản

- **`string`** (chuỗi): đoạn văn bản, bao trong nháy đơn `'...'`, nháy kép `"..."` hoặc dấu huyền ngược (backtick) `` `...` `` (template literal). Ví dụ `"Xin chào"`.
- **`number`** (số): số nguyên và số thực đều dùng kiểu `number`. Ví dụ `5`, `3.14`, `-7`.
- **`boolean`** (logic): chỉ hai giá trị `true` (đúng) và `false` (sai). Thường là kết quả của so sánh.
- **`null`**: giá trị đặc biệt biểu thị "không có giá trị" theo ý định.
- **`undefined`**: giá trị của biến đã khai báo bằng `let` nhưng chưa được gán.

Cả `null` và `undefined` đều nghĩa là "không có giá trị". Khác nhau ở chỗ ai đặt: bạn tự gán `null` khi muốn nói "chỗ này trống"; JavaScript tự đặt `undefined` khi bạn chưa gán gì.

JavaScript còn vài kiểu nữa, trong đó `object` (đối tượng) học ở bài 015. Năm kiểu trên đủ dùng cho cả bậc L0.

## 2. Toán tử `typeof`

`typeof <giá trị>` là toán tử một đối số trả về một **tên kiểu** (chuỗi):

```js
console.log(typeof "Xin chào"); // string
console.log(typeof 5);          // number
console.log(typeof true);       // boolean
console.log(typeof null);       // object
```

Dòng cuối gây bất ngờ: `typeof null` trả về `"object"`, không phải `"null"`. Đây là lỗi có từ những bản JavaScript đầu tiên, được giữ lại để các trang web cũ không hỏng. Vì vậy đừng dùng `typeof` để kiểm tra `null`; hãy so sánh trực tiếp `value === null`.

## 3. Khi kiểu không khớp

Dùng một giá trị theo cách mà kiểu của nó không hỗ trợ thì Node.js báo `TypeError`. Hai trường hợp hay gặp:

- Gọi thứ không phải hàm. `"Xin chào".length` là **thuộc tính**: nó là số ký tự của chuỗi, đọc thẳng, không có `()`.
- Đọc thuộc tính của `null` hoặc `undefined`. Hai giá trị này không có thuộc tính nào.

Riêng phép tính với số thì không báo lỗi. Khi không tính ra số được, JavaScript trả về giá trị đặc biệt `NaN` (Not a Number), và `typeof NaN` vẫn là `"number"`.

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `data_types.js`

```js
let message = "Xin chào";
let count = 5;
let isReady = true;
let nothing = null;
let notSet;
console.log(typeof message);
console.log(typeof count);
console.log(typeof isReady);
console.log(typeof nothing);
console.log(typeof notSet);
console.log(typeof undeclaredName);
```

Kết quả:

```text
string
number
boolean
object
undefined
undefined
```

Vì sao viết thế này?

- `message` là chuỗi nên `typeof` trả `string`; `count` là số nên `number`; `isReady` là boolean nên `boolean`.
- `nothing = null` nên `typeof` trả `object` (lỗi cũ của ngôn ngữ, không phải `null`).
- `notSet` chỉ khai báo bằng `let` chưa gán nên `typeof` trả `undefined`.
- `undeclaredName` chưa bao giờ được khai báo nên `typeof` cũng trả `undefined` (đây là trường hợp đặc biệt của `typeof`, không báo lỗi).

## Cùng làm (We Do): `we_do_booleans.js`

Yêu cầu: với hai số `a = 5`, `b = 3`, in xem `a` có lớn hơn `b` không, rồi in kiểu của kết quả đó. Trước khi chạy, hãy đoán hai dòng sẽ in ra. Chép khung dưới đây, điền các chỗ `____`, rồi chạy `node we_do_booleans.js`. Gợi ý: dấu `>` so sánh hai số; kiểu của một giá trị lấy bằng toán tử nào ở mục 2?

```js
let a = 5;
let b = 3;
console.log(a ____ b);
console.log(____ (a > b));
```

Đáp án (`we_do_booleans.js`):

```js
let a = 5;
let b = 3;
console.log(a > b);
console.log(typeof (a > b));
```

Kết quả:

```text
true
boolean
```

Điểm cần nhớ: `a > b` tạo ra giá trị `true` (vì 5 lớn hơn 3), và `typeof` của biểu thức so sánh là `"boolean"`.

## Tự làm (You Do)

1. **`you_do_1.js`** — tạo ba biến `greeting` (chuỗi), `year` (số), `isLearning` (boolean), in `typeof` của mỗi biến. Kết quả mong đợi: `string`, `number`, `boolean` (mỗi kiểu một dòng).

2. **`you_do_2.js`** — tạo `nothing = null` và `notSet` (chỉ khai báo, chưa gán), in `typeof` của mỗi biến. Kết quả mong đợi: `object`, `undefined` (mỗi kiểu một dòng).

3. **`you_do_3.js`** — tạo `notANumber = NaN`, in `typeof notANumber`. Kết quả mong đợi: `number` (vì `NaN` vẫn thuộc kiểu `number`).

# Lỗi hay gặp

Mỗi lỗi dưới đây có file `broken_*.js` trong `code/`; `run.sh` kiểm tra rằng chúng báo đúng lỗi.

## 1. Gọi `.length()` như hàm trên chuỗi

Sai (`broken_length_function.js`):

```js
"Xin chào".length();
```

Lỗi thật:

```text
TypeError: "Xin chào".length is not a function
```

Vì sao: `.length` trên chuỗi là **thuộc tính** (trả số chiều dài), không phải hàm, nên không thể gọi với `()`. Cách sửa: dùng `"Xin chào".length` (không dùng ngoặc gọi).

## 2. Truy cập thuộc tính trên `null`

Sai (`broken_null_property.js`):

```js
let nothing = null;
nothing.foo;
```

Lỗi thật:

```text
TypeError: Cannot read properties of null (reading 'foo')
```

Vì sao: `null` không có thuộc tính, nên không thể đọc `nothing.foo`. Cách sửa: gán giá trị thật trước khi đọc. Bài 007 dạy cách kiểm tra `null` trước bằng `if`.

## 3. Truy cập thuộc tính trên `undefined`

Sai (`broken_undefined_property.js`):

```js
let notSet;
notSet.foo;
```

Lỗi thật:

```text
TypeError: Cannot read properties of undefined (reading 'foo')
```

Vì sao: `notSet` chưa có giá trị nên là `undefined`, không thể đọc thuộc tính. Cách sửa: gán giá trị cho `notSet` trước khi đọc thuộc tính.

# Tóm tắt

- Năm kiểu cơ bản: `string`, `number`, `boolean`, `null`, `undefined`.
- `typeof <giá trị>` trả về tên kiểu; `typeof null` trả `object`, nên kiểm tra `null` bằng `=== null`.
- `NaN` thuộc kiểu `number`.
- `null` là "không có giá trị" theo ý định; `undefined` là chưa gán giá trị.
- Đọc thuộc tính của `null`/`undefined`, hoặc gọi thứ không phải hàm, báo `TypeError`.

Bài tiếp theo: `004-type-conversion` — chuyển đổi kiểu ngầm và tường minh, tránh bẫy `"5" + 1`.
