---
title: "Ép kiểu"
track: nodejs/javascript
level: L0
prereqs:
  - tracks/nodejs/javascript/L0-beginner/003-data-types
status: verified
scene3d: null
sources:
  - https://javascript.info/type-conversions  # String(), Number(), chuyển đổi ngầm/tường minh
  - https://eloquentjavascript.net/  # Eloquent JavaScript 3rd ed., ch. 1, chuyển đổi tự động (pp. 18)
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number  # hàm Number()
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String  # hàm String()
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Giải thích sự khác biệt giữa chuyển đổi kiểu ngầm (tự động) và tường minh (dùng `String()`, `Number()`, `Boolean()`).
- Dùng `String()`, `Number()`, `Boolean()` để chuyển đổi giá trị sang kiểu mong muốn và giải thích kết quả với `null`, `undefined`, chuỗi không phải số.
- Nhận ra và tránh bẫy `"5" + 1` (nối chuỗi thay vì cộng số).
- Giải thích kết quả của `Number()` với chuỗi không phải số, chuỗi rỗng, `null`, `undefined` và của `Boolean` với các giá trị falsy.

# Giải thích

Ở bài 003, bạn đã biết mỗi giá trị có một kiểu và dùng `typeof` để kiểm tra. Bài này dạy cách chuyển đổi giữa các kiểu — đôi khi JavaScript tự làm, đôi khi bạn phải làm chủ động.

JavaScript rất "dễ dãi": khi bạn áp dụng một toán tử cho giá trị sai kiểu, nó cố gắng chuyển đổi kiểu một cách lặng lẽ, gọi là **chuyển đổi kiểu ngầm** (implicit coercion). Quy tắc này thường không theo ý bạn, nên cần nắm rõ để tránh lỗi.

## 1. Chuyển đổi kiểu tường minh

Dùng hàm dựng sẵn để ép kiểu chủ động:

- `String(giá trị)`: chuyển sang chuỗi. `String(123)` → `"123"`.
- `Number(giá trị)`: chuyển sang số. `Number("456")` → `456`. Chuỗi không phải số → `NaN`.
- `Boolean(giá trị)`: chuyển sang boolean. `0`, `""`, `null`, `undefined`, `NaN` → `false`; giá trị khác → `true`.

```js
console.log(String(123));   // "123"
console.log(Number("456")); // 456
console.log(Boolean(0));    // false
```

## 2. Chuyển đổi kiểu ngầm và bẫy `"5" + 1`

Khi dùng toán tử `+` với một chuỗi, JavaScript chuyển số kia sang chuỗi và nối chuỗi, thay vì cộng số:

```js
console.log("5" + 1); // "51" (không phải 6)
```

Để cộng số, phải chuyển chuỗi sang số trước:

```js
console.log(Number("5") + 1); // 6
```

Ngoài ra, `"5" - 1` dùng toán tử trừ (chỉ có ý nghĩa với số), nên JavaScript chuyển `"5"` thành số: `"5" - 1` → `4`. Còn `"5" * "2"` → `10` (nhân hai chuỗi số cũng thành số).

## 3. Kết quả của chuyển đổi thất bại

`Number("không phải số")` trả về `NaN` (không báo lỗi), và mọi phép tính với `NaN` đều cho `NaN`. `null` thành số là `0`, còn `undefined` thành số là `NaN`. `Boolean` của chuỗi rỗng `""` là `false`, nhưng `Boolean("0")` là `true` (chuỗi không rỗng đều là true).

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `type_conversion.js`

```js
console.log(String(123));
console.log(Number("456"));
console.log("5" + 1);
console.log(Number("5") + 1);
console.log(Boolean(0));
console.log(Boolean(""));
```

Kết quả:

```text
123
456
51
6
false
false
```

Vì sao viết thế này?

- `String(123)` đưa số `123` thành chuỗi `"123"`.
- `Number("456")` đưa chuỗi `"456"` thành số `456`.
- `"5" + 1` là bẫy: JavaScript nối chuỗi `"5"` và `"1"` → `"51"`.
- `Number("5") + 1` chuyển `"5"` thành số trước, rồi cộng → `6`.
- `Boolean(0)` và `Boolean("")` đều là `false` (giá trị "trống" thành false).

## Cùng làm (We Do): `we_do_convert.js`

Yêu cầu: với `input = "25"` (chuỗi từ ô nhập liệu), chuyển thành số bằng `Number(input)`, lưu vào `age`. In kiểu của `input`, kiểu của `age`, rồi `age + 1` và `"Tuổi: " + age`. Kết quả cần đạt: `string`, `number`, `26`, `Tuổi: 25`. Điền vào hai chỗ trống dưới đây, rồi chạy `node we_do_convert.js`. Gợi ý: phải dùng `Number(input)` trước khi cộng, nếu không `"25" + 1` sẽ ra `"251"`.

```js
let input = "25";
let age = ____;      // BẠN ĐIỀN 1: chuyển input sang số
console.log(typeof input);
console.log(typeof age);
console.log(____);   // BẠN ĐIỀN 2: in kết quả age + 1
console.log("Tuổi: " + age);
```

Đáp án (`we_do_convert.js`):

```js
let input = "25";
let age = Number(input);
console.log(typeof input);
console.log(typeof age);
console.log(age + 1);
console.log("Tuổi: " + age);
```

Kết quả:

```text
string
number
26
Tuổi: 25
```

Điểm cần nhớ: `typeof input` là `"string"` vì `input` vẫn là chuỗi; `typeof age` là `"number"` sau khi `Number()`. `age + 1` là `26` (số cộng số), còn `"Tuổi: " + age` là `"Tuổi: 25"` (chuỗi nối số).

## Tự làm (You Do)

1. **`you_do_1.js`** — tạo `num = Number("100")`, in `typeof num` và `num + 1`. Kết quả mong đợi: `number` rồi `101`.

2. **`you_do_2.js`** — tạo `flag = Boolean("hello")`, in `typeof flag` và `flag`; rồi tạo `empty = Boolean("")`, in `empty`. Kết quả mong đợi: `boolean`, `true`, `false`.

3. **`you_do_3.js`** — tạo `text = String(42)`, in `typeof text` và `"Giá trị: " + text`. Kết quả mong đợi: `string` rồi `Giá trị: 42`.

# Lỗi hay gặp

Mỗi mục dưới đây có file trong `code/`; `run.sh` chạy thử và xác nhận kết quả thật.

## 1. Đoán sai: `"5" + 1`

Sai (`broken_concat.js`):

```js
console.log("5" + 1);
console.log("5" - 1);
console.log("5" * "2");
```

Kết quả thật:

```text
51
4
10
```

Vì sao: `+` với một chuỗi là nối chuỗi (chuyển `1` thành `"1"`), không phải cộng số. `-` và `*` chỉ có ý nghĩa với số, nên JavaScript chuyển `"5"` thành số trước: `"5" - 1` → `4`, `"5" * "2"` → `10`. Cách dùng: chuyển chuỗi thành số bằng `Number()` trước khi tính, ví dụ `Number("5") + 1` cho `6`.

## 2. `Number()` của chuỗi không phải số → `NaN`

Sai (`broken_nan.js`):

```js
console.log(Number("abc"));
console.log(NaN + 1);
```

Kết quả thật:

```text
NaN
NaN
```

Vì sao: `Number("abc")` không chuyển được, trả về `NaN` (không báo lỗi), và mọi phép tính với `NaN` đều cho `NaN`. Cách dùng: kiểm tra `Number.isNaN(...)` trước khi tính.

## 3. `Number()` của chuỗi rỗng, `null`, `undefined`

Sai (`broken_number_zero.js`):

```js
console.log(Number(""));
console.log(Number(" "));
console.log(Number(null));
console.log(Number(undefined));
```

Kết quả thật:

```text
0
0
0
NaN
```

Vì sao: chuỗi rỗng và chuỗi chỉ có khoảng trắng thành số là `0`; `null` thành số là `0`; `undefined` thành số là `NaN`. Đây là lý do `0 == ''` là `true` (sẽ gặp lại ở bài 006).

## 4. `Boolean("0")` là `true` nhưng `Boolean(0)` là `false`

Sai (`broken_boolean_zero.js`):

```js
console.log(Boolean("0"));
console.log(Boolean(0));
```

Kết quả thật:

```text
true
false
```

Vì sao: `"0"` là chuỗi không rỗng nên là `true`; `0` là giá trị falsy nên là `false`. Cách dùng: đừng nhầm chuỗi `"0"` với số `0`.

## 5. Gọi `.toFixed()` trên chuỗi

Sai (`broken_toFixed_on_string.js`):

```js
"10".toFixed(2);
```

Lỗi thật:

```text
TypeError: "10".toFixed is not a function
```

Vì sao: `.toFixed()` là hàm của **số**, không phải chuỗi. `"10"` là chuỗi, nên không có hàm này. Cách sửa: `Number("10").toFixed(2)` (chuyển sang số trước khi gọi).

# Tóm tắt

- Chuyển đổi tường minh: `String()`, `Number()`, `Boolean()`; chuyển đổi ngầm do JavaScript tự làm, thường không theo ý muốn.
- `"5" + 1` cho `"51"` (nối chuỗi); phải dùng `Number("5") + 1` để ra `6`.
- `Number()` của chuỗi không phải số cho `NaN`; `null` thành số là `0`, `undefined` thành số là `NaN`.
- `Boolean("0")` là `true` (chuỗi không rỗng); `Boolean(0)` là `false`.
- Gọi hàm của kiểu khác trên giá trị sai kiểu báo `TypeError`.

Bài tiếp theo: `005-operators` — dùng toán tử số học, gán, tăng giảm.
