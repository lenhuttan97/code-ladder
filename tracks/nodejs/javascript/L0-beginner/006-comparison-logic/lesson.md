---
title: "So sánh và logic"
track: nodejs/javascript
level: L0
prereqs:
  - tracks/nodejs/javascript/L0-beginner/004-type-conversion
  - tracks/nodejs/javascript/L0-beginner/005-operators
status: verified
scene3d: null
sources:
  - https://javascript.info/comparison  # so sánh > < >= <=, == vs ===
  - https://javascript.info/logical-operators  # && || !, giá trị truthy/falsy, ??
  - https://eloquentjavascript.net/  # Eloquent JavaScript 3rd ed., ch. 1, so sánh và logic (pp. 16–18)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Dùng `> < >= <=` để so sánh số và giải thích kết quả `true`/`false`.
- Dùng `===` và `!==` để so sánh đúng kiểu, biết tại sao tránh `==`.
- Dùng `&&`, `||`, `!` và phân biệt giá trị truthy/falsy.
- Dùng `??` và nói rõ khi nào khác với `||` (trên `0` và `''`).

# Giải thích

Ở bài 004 bạn đã học chuyển đổi kiểu ngầm/tường minh; ở bài 005 bạn đã học
toán tử số học. Bài này dạy so sánh và logic — cần cho rẽ nhánh (bài 007) và
kiểm tra điều kiện trong chương trình. Vì `==` ép kiểu như bài 004, nên dùng
`===`.

## 1. So sánh `> < >= <=`

`>` lớn hơn, `<` nhỏ hơn, `>=` lớn hơn hoặc bằng, `<=` nhỏ hơn hoặc bằng. Kết
quả luôn là `true` hoặc `false`.

- `5 > 3` → `true`
- `5 < 3` → `false`
- `5 >= 5` → `true`
- `3 <= 2` → `false`

## 2. `===` và `!==` (tránh `==`)

`===` so sánh cả giá trị lẫn kiểu. `'5' === 5` là `false` vì kiểu khác.
`!==` là phân biệt. `==` so sánh lỏng lẻo (ép kiểu), ví dụ `0 == ''` là `true`
vì `Number('')` là `0`, nên `0 == 0`. Dễ gây hiểu lầm, nên **không dùng `==`**,
dùng `===`.

- `null === undefined` → `false` (khác kiểu)
- `null == undefined` là `true`, nhưng `null === undefined` là `false` — thêm
  lý do để dùng `===`.

## 3. Logic `&&`, `||`, `!` và truthy/falsy

`&&` (và), `||` (hoặc), `!` (phủ định).
Giá trị **falsy** (được coi là false): `0`, `''`, `null`, `undefined`,
`NaN`, `false`. Còn lại là truthy.

- `true && false` → `false`
- `true || false` → `true`
- `!true` → `false`

## 4. `??` so với `||`

`a ?? b` trả về `a` nếu `a` không phải `null`/`undefined`, ngược lại `b`.
`a || b` trả về `b` nếu `a` falsy (bao gồm `0` và `''`).

- `0 || 10` → `10` (vì `0` falsy)
- `0 ?? 10` → `0` (vì `0` không null/undefined)
- `'' || 'x'` → `'x'`
- `'' ?? 'x'` → `''` (chuỗi rỗng không phải null/undefined)

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất
cả.

## Ví dụ mẫu (I Do): `comparison.js`
```js
console.log('5 > 3:', 5 > 3);   // true
console.log('5 < 3:', 5 < 3);   // false
console.log('5 >= 5:', 5 >= 5);  // true
console.log('3 <= 2:', 3 <= 2);  // false

console.log("'5' === 5:", '5' === 5);       // false
console.log('5 === 5:', 5 === 5);         // true
console.log('null === undefined:', null === undefined);  // false

console.log("0 == '':", 0 == '');  // true — không nên dùng ==

console.log('true && false:', true && false);  // false
console.log('true || false:', true || false);  // true
console.log('!true:', !true);  // false

console.log('Boolean(0):', Boolean(0));      // false
console.log("Boolean(''):", Boolean(''));     // false
console.log('Boolean(null):', Boolean(null));   // false
console.log('Boolean(undefined):', Boolean(undefined)); // false
console.log('Boolean(NaN):', Boolean(NaN));    // false

console.log('0 || 10:', 0 || 10);   // 10
console.log('0 ?? 10:', 0 ?? 10);   // 0
console.log("'' || 'x':", '' || 'x'); // x
console.log("'' ?? 'x':", '' ?? 'x'); // (chuỗi rỗng)

console.log("Number(''):", Number(''));   // 0
console.log('Number.isNaN(NaN):', Number.isNaN(NaN)); // true
```
Kết quả:
```text
5 > 3: true
5 < 3: false
5 >= 5: true
3 <= 2: false
'5' === 5: false
5 === 5: true
null === undefined: false
0 == '': true
true && false: false
true || false: true
!true: false
Boolean(0): false
Boolean(''): false
Boolean(null): false
Boolean(undefined): false
Boolean(NaN): false
0 || 10: 10
0 ?? 10: 0
'' || 'x': x
'' ?? 'x': 
Number(''): 0
Number.isNaN(NaN): true
```
Vì sao viết thế này?

- `5 >= 5` là `true` vì bằng nhau vẫn thỏa `>=`.
- `'5' === 5` là `false`: chuỗi khác số, strict so sánh cả kiểu.
- `0 == ''` là `true` vì `==` ép kiểu: `Number('')` là `0`, nên `0 == 0`.
- `Boolean` của tất cả giá trị falsy là `false`.
- `0 || 10` là `10` nhưng `0 ?? 10` là `0`: `||` bị lừa bởi `0` falsy, `??` không.
- `Number.isNaN(NaN)` là `true`: dùng hàm này để kiểm tra `NaN`, không phải `===`.

## Cùng làm (We Do): `we_do_comparison.js`

Yêu cầu: với `tuoi = 19` và `coPhuHuynh = true`, tính `duocPhep = tuoi >= 18
&& coPhuHuynh` (đủ 18 tuổi và có phụ huynh), rồi in `duocPhep`. Kết quả
cần đạt: `true`. Điền vào hai chỗ trống sau, chạy `node we_do_comparison.js`.
Gợi ý: `>=` là so sánh, `&&` yêu cầu cả hai điều kiện.
```js
let tuoi = 19;
let coPhuHuynh = true;
let duocPhep = tuoi ____ 18 ____ coPhuHuynh;
console.log(duocPhep);
```
Đáp án (`we_do_comparison.js`):
```js
let tuoi = 19;
let coPhuHuynh = true;
let duocPhep = tuoi >= 18 && coPhuHuynh;
console.log(duocPhep);
```
Kết quả:
```text
true
```

## Tự làm (You Do)

1. **`you_do_1.js`** — in `10 > 5` và `10 < 5`. Kết quả: `true`, `false`.
2. **`you_do_2.js`** — in `'5' === 5` và `5 === 5`. Kết quả: `false`, `true`.
3. **`you_do_3.js`** — in `Boolean('')` và `Boolean('0')`. Kết quả: `false`, `true`.
4. **`you_do_4.js`** — in `null || 5` và `null ?? 5`. Kết quả: `5`, `5`.
Giải pháp các bài này nằm trong `code/` và được `run.sh` kiểm tra.

# Lỗi hay gặp

Mỗi lỗi/hiểu lầm dưới đây có file `broken_*.js` trong `code/`; `run.sh` chạy
thử và xác nhận kết quả thực. Nhiều mục là hiểu lầm, không phải lỗi thật.

## 1. Suy luận `0 == ''` là false

Sai (`broken_eq_loose.js`):
```js
console.log(0 == '');
```
Kết quả thực:
```text
true
```
Vì sao: `==` ép kiểu theo quy tắc bài 004: `Number('')` là `0`, nên `0 == ''`
trở thành `0 == 0`, kết quả `true`. Hiểu lầm: nghĩ là `false`.
Khác biệt: `0 === ''` là `false` (strict). Cách dùng: luôn dùng `===`.

## 2. Suy luận `'5' === 5` là true

Sai (`broken_strict_number_string.js`):
```js
console.log('5' === 5);
```
Kết quả thực:
```text
false
```
Vì sao: `===` so sánh cùng kiểu, chuỗi `'5'` khác số `5`. Hiểu lầm: nghĩ là
`true`. Cách dùng: `===` là chuẩn, tránh `==`.

## 3. Suy luận `NaN === NaN` là true

Sai (`broken_nan.js`):
```js
console.log(NaN === NaN);
```
Kết quả thực:
```text
false
```
Vì sao: `NaN` không bằng bất cứ gì, kể cả chính nó. Hiểu lầm: nghĩ là `true`.
Cách kiểm tra đúng: `Number.isNaN(NaN)` là `true`.

## 4. Suy luận `0 || 10` và `0 ?? 10` giống nhau

Sai (`broken_or_vs_nullish.js`):
```js
console.log(0 || 10);
console.log(0 ?? 10);
```
Kết quả thực:
```text
10
0
```
Vì sao: `0` falsy nên `||` trả về `10`; nhưng `0` không null/undefined nên
`??` trả về `0`. Hiểu lầm: nghĩ cả hai đều `10` hoặc đều `0`.

# Tóm tắt

- So sánh: `> < >= <=`; kết quả luôn `true`/`false`.
- `===` / `!==`: so sánh đúng kiểu; `==` ép kiểu, dễ hiểu lầm, nên bỏ qua.
- `&& || !`: logic; `0`, `''`, `null`, `undefined`, `NaN`, `false` là falsy.
- `??`: trả về trái nếu không null/undefined; khác `||` trên `0` và `''`.
Bài tiếp theo: `007-conditionals` — rẽ nhánh if/else, switch, toán tử ba ngôi.
