---
title: "Toán tử"
track: nodejs/javascript
level: L0
prereqs:
  - tracks/nodejs/javascript/L0-beginner/003-data-types
status: verified
scene3d: null
sources:
  - https://javascript.info/operators  # toán tử số học, gán, tăng giảm, độ ưu tiên
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators  # danh sách toán tử số học và gán
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Operator_precedence  # thứ tự ưu tiên, ** cao hơn * / %
  - https://eloquentjavascript.net/  # Eloquent JavaScript 3rd ed., ch. 1, toán tử và độ ưu tiên (pp. 12–13)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Dùng toán tử số học `+ - * / % **` và phân biệt chia `/` với lấy dư `%`.
- Dùng gán `=` và gán kết hợp `+=`, `-=` để cập nhật giá trị biến.
- Dùng `++`, `--` và nói rõ sự khác nhau giữa viết trước (`++x`) và viết sau (`x++`).
- Dùng ngoặc đơn `( )` để kiểm soát độ ưu tiên của toán tử.

# Giải thích

Ở bài 003 bạn đã biết các kiểu dữ liệu và dùng `typeof` để kiểm tra. Bài này dạy
cách tính toán với số — cần thiết cho hầu hết mọi chương trình (điểm, tiền, chiều dài).

## 1. Toán tử số học

`+ - * /` là cộng, trừ, nhân, chia. `%` lấy phần dư. `**` là lũy thừa.

- `6 / 3` → `2`
- `10 / 3` → `3.3333333333333335`: không chia hết thì ra số thập phân. Máy chỉ
  lưu được một số chữ số nhất định nên đây là số gần đúng, chữ số cuối bị lệch.
- `10 % 3` → `1`: 10 chia 3 được 3, dư 1.
- `2 ** 3` → `8`: 2 nhân với chính nó 3 lần.
- `1 / 0` → `Infinity` (vô cực), không báo lỗi.

Toán tử `+` với chuỗi (nối chuỗi) là bài 004; ở bài này chỉ dùng `+` với số.

## 2. Gán và gán kết hợp

`=` gán giá trị cho biến. `diem += 5` là viết tắt của `diem = diem + 5`;
tương tự `diem -= 3` là `diem = diem - 3`, dùng để cập nhật biến.

## 3. Tăng giảm một đơn vị

`x++` tăng `x` lên 1; `x--` giảm `x` xuống 1.

- Viết sau (`x++`): trả về giá trị **cũ** của `x`, rồi mới tăng.
- Viết trước (`++x`): tăng trước, rồi trả về giá trị **mới**.

## 4. Độ ưu tiên

JavaScript tính `**` trước, rồi tới `*` `/` `%`, sau cùng là `+` `-`. Các phép
cùng cấp trong hai nhóm sau tính từ trái sang phải. Muốn đổi thứ tự, dùng ngoặc
đơn `( )`: phép trong ngoặc được tính trước.

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất
cả.

## Ví dụ mẫu (I Do): `operators.js`

```js
let a = 10;
let b = 3;

console.log(a + b);   // 13
console.log(a - b);   // 7
console.log(a * b);   // 30
console.log(a / b);   // 3.3333333333333335
console.log(1 / 0);   // Infinity
console.log(a % b);   // 1
console.log(7 % 2);   // 1
console.log(2 % 7);   // 2
console.log(a ** b);  // 1000

let diem = 50;
diem += 5;
diem -= 3;
console.log(diem);    // 52

let x = 1;
x++;
console.log(x);       // 2

let y = 1;
console.log(y++);     // 1 (giá trị cũ, rồi mới tăng)
console.log(y);       // 2

console.log(2 + 3 * 4);     // 14 (nhân trước)
console.log((2 + 3) * 4);   // 20 (ngoặc trước)
```

Kết quả:

```text
13
7
30
3.3333333333333335
Infinity
1
1
2
1000
52
2
1
2
14
20
```

Vì sao viết thế này?

- `1 / 0` cho `Infinity`, không báo lỗi.
- `diem += 5` rồi `diem -= 3` cập nhật biến từng bước; `diem` cuối là `52`.
- `x++` viết sau: `x` thành `2`; `y++` in giá trị cũ `1`, rồi `y` mới `2`.
- `2 + 3 * 4` là `14` vì nhân trước cộng; `(2 + 3) * 4` là `20` vì ngoặc
  trước hết.

## Cùng làm (We Do): `we_do_operators.js`

Yêu cầu: với `canh = 4` (cạnh hình vuông), tính `dienTich` và in ra. Tăng
`canh` lên 1 bằng toán tử ở mục 3, tính lại `dienTich`, rồi in `dienTich` và
`canh`. Kết quả cần đạt: `16`, `25`, `5`. Chép khung dưới đây, điền các chỗ
`____`, rồi chạy `node we_do_operators.js`. Gợi ý: diện tích hình vuông là cạnh
nhân cạnh; `canh` đổi thì `dienTich` có tự đổi theo không?

```js
let canh = 4;
let dienTich = ____;
console.log(dienTich);
____;
dienTich = ____;
console.log(dienTich);
console.log(canh);
```

Đáp án (`we_do_operators.js`):

```js
let canh = 4;
let dienTich = canh * canh;
console.log(dienTich);
canh++;
dienTich = canh * canh;
console.log(dienTich);
console.log(canh);
```

Kết quả:

```text
16
25
5
```

`dienTich` không tự đổi khi `canh` đổi. Nó giữ `16` cho tới khi bạn gán lại.

## Tự làm (You Do)

1. **`you_do_1.js`** — tạo `a = 7`, `b = 3`, in `a + b`, `a - b`, `a * b`.
   Kết quả: `10`, `4`, `21`.

2. **`you_do_2.js`** — tạo `p = 100`, rồi `p += 10` và `p -= 25`, in `p`.
   Kết quả: `85`.

3. **`you_do_3.js`** — tạo `i = 0`, `i++`, rồi in `++i`. Kết quả: `2`.

4. **`you_do_4.js`** — in `(10 - 2) * 3 + 4 % 2`. Kết quả: `24`.

Đáp án các bài này nằm trong `code/` và được `run.sh` kiểm tra.

# Lỗi hay gặp

Mỗi mục dưới đây có file `broken_*.js` trong `code/`; `run.sh` chạy và
kiểm tra kết quả. Mục 3 và 4 không báo lỗi, chỉ cho kết quả khác điều bạn nghĩ.

## 1. Tăng một số trực tiếp

Sai (`broken_increment_literal.js`):

```js
5++;
```

Lỗi thật:

```text
SyntaxError: Invalid left-hand side expression in postfix operation
```

Vì sao: `++` chỉ dùng được trên **biến** đã khai báo, không dùng trên số
nguyên `5`. Cách dùng đúng: `let n = 5; n++;`.

## 2. Tăng biến `const`

Sai (`broken_increment_const.js`):

```js
const diem = 100;
diem++;
```

Lỗi thật:

```text
TypeError: Assignment to constant variable.
```

Vì sao: `const` không cho gán lại, còn `diem++` là `diem = diem + 1`.
Nếu giá trị không đổi, dùng `const` không `++`; cần thay đổi thì dùng `let`.

## 3. Quên giá trị trả về của `x++`

Sai (`broken_postfix_assign.js`):

```js
let x = 5;
x = x++;
console.log(x);
```

Kết quả thật:

```text
5
```

Vì sao: `x++` tăng `x` thành `6` nhưng trả về giá trị cũ `5`; phép gán lại đặt
`5` vào `x`. Sửa: viết `x++;` một mình, không gán.

## 4. Đoán sai kết quả vì độ ưu tiên

Sai (hiểu lầm, không phải lỗi; file `broken_precedence.js`):

```js
console.log(10 - 2 * 3);
```

Người mới thường đọc từ trái sang phải: `10 - 2 = 8`, rồi `8 * 3 = 24`.
Kết quả thật:

```text
4
```

Vì sao: `*` được tính trước `-` (độ ưu tiên cao hơn), nên `2 * 3 = 6`, rồi
`10 - 6 = 4`. Để trừ trước, dùng ngoặc: `(10 - 2) * 3` cho `24`.

# Tóm tắt

- Số học: `+ - * / % **`; chia `/` có thể ra số thập phân, `%` lấy dư, `**` lũy thừa;
  `1 / 0` cho `Infinity`, không báo lỗi.
- Gán: `=`, `+=`, `-=` (viết tắt của `diem = diem + 5`).
- Tăng giảm: `x++` trả về giá trị cũ rồi tăng; `++x` tăng trước rồi trả về.
- Độ ưu tiên: `**`, rồi `* / %`, rồi `+ -`; dùng `( )` khi muốn thay đổi thứ tự.
- `++` cần biến `let`; `const` thì không tăng được.

Bài tiếp theo: `006-comparison-logic` — so sánh `===` và logic `&&`, `||`.
