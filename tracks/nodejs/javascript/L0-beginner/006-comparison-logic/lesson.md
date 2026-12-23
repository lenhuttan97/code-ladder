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
  - https://javascript.info/logical-operators  # && || !, giá trị truthy/falsy
  - https://javascript.info/nullish-coalescing-operator  # ?? và khác biệt với ||
  - https://eloquentjavascript.net/  # Eloquent JavaScript 3rd ed., ch. 1, so sánh và logic (pp. 16–18)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Dùng `> < >= <=` để so sánh số và giải thích kết quả `true`/`false`.
- Dùng `===` và `!==` để so sánh, giải thích vì sao tránh `==`.
- Dùng `&&`, `||`, `!` và phân biệt giá trị truthy/falsy.
- Chọn giữa `??` và `||` khi đặt giá trị thay thế.

# Giải thích

Ở bài 004 bạn đã thấy JavaScript tự chuyển kiểu; ở bài 005 bạn đã tính toán với
số. Bài này dạy cách đặt câu hỏi đúng/sai cho chương trình: đủ tuổi chưa, có tên
chưa, giỏ hàng có trống không. Bài 007 sẽ dùng câu trả lời để rẽ nhánh.

## 1. So sánh `> < >= <=`

`>` lớn hơn, `<` nhỏ hơn, `>=` lớn hơn hoặc bằng, `<=` nhỏ hơn hoặc bằng. Kết
quả luôn là `true` hoặc `false`.

- `5 > 3` → `true`
- `5 >= 5` → `true` (bằng nhau vẫn thỏa `>=`)
- `3 <= 2` → `false`

## 2. Bằng nhau: `===` và `!==`

`===` hỏi "có cùng kiểu và cùng giá trị không?". `!==` hỏi ngược lại.

- `5 === 5` → `true`
- `'5' === 5` → `false`: một bên là chuỗi, một bên là số.
- `'5' !== 5` → `true`

JavaScript còn có `==`. Nó tự chuyển kiểu trước khi so sánh (chuyển đổi ngầm ở
bài 004), nên cho kết quả khó đoán: `0 == ''` là `true` vì `''` được chuyển
thành `0`. Trong khóa này ta luôn dùng `===`.

## 3. Logic `&&`, `||`, `!` và giá trị falsy

- `a && b` (và): đúng khi cả hai cùng đúng.
- `a || b` (hoặc): đúng khi có ít nhất một bên đúng.
- `!a` (không): đảo ngược, `!true` là `false`.

Khi JavaScript cần đúng/sai mà gặp một giá trị khác, nó xét như `Boolean()` ở
bài 004. Các giá trị bị coi là sai gọi là **falsy**: `false`, `0`, `''`, `null`,
`undefined`, `NaN`. Gần như mọi giá trị còn lại là **truthy** (coi là đúng), kể
cả chuỗi `'0'`.

## 4. Giá trị thay thế: `||` và `??`

Với `||`, kết quả không nhất thiết là `true`/`false`. `a || b` trả về `a` nếu `a`
truthy, ngược lại trả về `b`. Người ta hay dùng nó để đặt giá trị thay thế:
`name || 'khách'`.

Cách đó có bẫy: `0` và `''` cũng falsy nên bị thay mất, dù có khi chúng là dữ
liệu thật. `a ?? b` chỉ lấy `b` khi `a` là `null` hoặc `undefined`.

- `0 || 10` → `10`, còn `0 ?? 10` → `0`
- `null || 10` → `10`, và `null ?? 10` → `10`

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất
cả.

## Ví dụ mẫu (I Do): `comparison.js`

Một quán cà phê xét đơn của khách. File có ba phần, mỗi phần kèm kết quả ngay
bên dưới.

Phần 1, so sánh:

```js
const age = 19;
const inputCode = '5';
console.log('Đủ 18 tuổi:', age >= 18);
console.log('Mã nhập === 5:', inputCode === 5);
console.log('Đổi sang số rồi so:', Number(inputCode) === 5);
```

```text
Đủ 18 tuổi: true
Mã nhập === 5: false
Đổi sang số rồi so: true
```

`inputCode` là chuỗi vì người dùng gõ vào. Thay vì dùng `==` để JavaScript tự
chuyển, ta tự gọi `Number()` rồi so bằng `===`; người đọc thấy rõ chỗ chuyển
kiểu.

Phần 2, ghép điều kiện:

```js
const hasCard = false;
const isBirthday = true;
console.log('Giảm giá:', hasCard || isBirthday);
console.log('Quà tặng:', hasCard && isBirthday);
console.log('Mời làm thẻ:', !hasCard);
```

```text
Giảm giá: true
Quà tặng: false
Mời làm thẻ: true
```

Giảm giá chỉ cần một lý do nên dùng `||`. Quà tặng cần đủ cả hai nên dùng `&&`.

Phần 3, giá trị thay thế:

```js
const note = '';
const sugarSpoons = 0;
console.log('Ghi chú:', note || 'không có');
console.log('Đường (dùng ||):', sugarSpoons || 2);
console.log('Đường (dùng ??):', sugarSpoons ?? 2);
```

```text
Ghi chú: không có
Đường (dùng ||): 2
Đường (dùng ??): 0
```

Ghi chú rỗng thì thay bằng chữ khác là hợp lý, `||` làm đúng việc. Còn khách
chọn 0 thìa đường là lựa chọn thật: `||` đổi thành 2 thìa là sai đơn, `??` giữ
đúng số `0`.

## Cùng làm (We Do): `we_do_comparison.js`

Yêu cầu: một phim dành cho người từ 18 tuổi, và khách phải có vé. Với
`age = 19`, `hasTicket = true`, tính `canEnter` rồi in ra; sau đó in xem khách có bị
từ chối không. Kết quả cần đạt: `true`, `false`. Chép khung dưới đây, điền các
chỗ `____`, rồi chạy `node we_do_comparison.js`. Gợi ý: người đúng 18 tuổi có
được vào không? Thiếu một trong hai điều kiện thì sao?

```js
const age = 19;
const hasTicket = true;
const canEnter = age ____ 18 ____ hasTicket;
console.log(canEnter);
console.log(____duocVao);
```

Đáp án (`we_do_comparison.js`):

```js
const age = 19;
const hasTicket = true;
const canEnter = age >= 18 && hasTicket;
console.log(canEnter);
console.log(!canEnter);
```

Kết quả:

```text
true
false
```

Đổi `age` thành `18`, rồi `17`, chạy lại từng lần. Nếu bạn điền `>` thay cho
`>=`, chỉ giá trị `18` mới làm lộ lỗi.

## Tự làm (You Do)

1. **`you_do_1.js`** — in `10 > 5` và `10 < 5`. Kết quả: `true`, `false`.
2. **`you_do_2.js`** — in `'5' === 5` và `5 === 5`. Kết quả: `false`, `true`.
3. **`you_do_3.js`** — in `Boolean('')` và `Boolean('0')`. Kết quả: `false`, `true`.
4. **`you_do_4.js`** — học sinh được `bonusPoints = 0`, giá trị thay thế là `5`.
   In kết quả khi dùng `??`, rồi khi dùng `||`. Kết quả: `0`, `5`. Dòng nào giữ
   đúng điểm của học sinh?

Đáp án các bài này nằm trong `code/` và được `run.sh` kiểm tra.

# Lỗi hay gặp

Mỗi lỗi/hiểu lầm dưới đây có file `broken_*.js` trong `code/`; `run.sh` chạy
và kiểm tra kết quả. Cả bốn đều không báo lỗi, chỉ cho kết quả khác điều bạn
nghĩ, nên càng khó phát hiện.

## 1. Nghĩ `0 == ''` là `false`

Sai (`broken_eq_loose.js`):

```js
console.log(0 == '');
```

Kết quả thật:

```text
true
```

Vì sao: `==` ép kiểu theo quy tắc bài 004: `Number('')` là `0`, nên `0 == ''`
trở thành `0 == 0`, kết quả `true`. Cách sửa: dùng `===`; `0 === ''` là `false`.

## 2. Nghĩ `'5' === 5` là `true`

Sai (`broken_strict_number_string.js`):

```js
console.log('5' === 5);
```

Kết quả thật:

```text
false
```

Vì sao: hai bên khác kiểu, chuỗi và số. Cách sửa: chuyển kiểu trước rồi mới so,
`Number('5') === 5` là `true`. Đừng đổi sang `==` cho "chạy được".

## 3. Nghĩ `NaN === NaN` là `true`

Sai (`broken_nan.js`):

```js
console.log(NaN === NaN);
```

Kết quả thật:

```text
false
```

Vì sao: theo quy định của ngôn ngữ, `NaN` không bằng giá trị nào, kể cả chính
nó. Cách sửa: kiểm tra bằng `Number.isNaN(...)`.

## 4. Nghĩ `0 || 10` và `0 ?? 10` giống nhau

Sai (`broken_or_vs_nullish.js`):

```js
console.log(0 || 10);
console.log(0 ?? 10);
```

Kết quả thật:

```text
10
0
```

Vì sao: `0` falsy nên `||` trả về `10`; nhưng `0` không null/undefined nên
`??` trả về `0`. Cách sửa: dùng `??` khi `0` hoặc `''` là dữ liệu hợp lệ.

# Tóm tắt

- So sánh: `> < >= <=`; kết quả luôn `true`/`false`.
- `===` / `!==`: so cả kiểu lẫn giá trị; không dùng `==`.
- `&&` cần cả hai đúng, `||` cần một bên đúng, `!` đảo ngược.
- Falsy: `false`, `0`, `''`, `null`, `undefined`, `NaN`; còn lại coi là truthy.
- Kiểm tra `NaN` bằng `Number.isNaN(...)`.
- `a ?? b` chỉ lấy `b` khi `a` là `null`/`undefined`; `a || b` lấy `b` cả khi `a`
  là `0` hoặc `''`.

Bài tiếp theo: `007-conditionals` — rẽ nhánh if/else, switch, toán tử ba ngôi.
