---
title: "Rẽ nhánh"
track: nodejs/javascript
level: L0
prereqs:
  - tracks/nodejs/javascript/L0-beginner/006-comparison-logic
status: verified
scene3d: null
sources:
  - https://javascript.info/ifelse  # if/else, if/else if/else, toán tử ba ngôi
  - https://javascript.info/switch  # lệnh switch, case, break, default
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Dùng `if / else if / else` để rẽ nhánh theo nhiều điều kiện.
- Dùng `switch` để chọn một trong nhiều giá trị khớp với một biểu thức.
- Dùng toán tử ba ngôi `cond ? a : b` để viết nhánh ngắn gọn.
- Đoán đúng nhánh nào chạy khi điều kiện là giá trị truthy/falsy (bài 006).

# Giải thích

Ở bài 006 bạn đã học so sánh (`===`, `>`...) và logic (`&&`, `||`, `??`). Bài này
dùng các biểu thức đó làm điều kiện để chương trình quyết định hành động.

## 1. if / else if / else

`if` kiểm tra điều kiện trong ngoặc. Nếu đúng, nó chạy khối lệnh trong `{ }`;
nếu sai, nó xuống `else if` kế tiếp, cuối cùng là `else`.

```js
if (score >= 90) {
  console.log("A");
} else if (score >= 80) {
  console.log("B");
} else {
  console.log("C");
}
```

Các điều kiện được xét từ trên xuống. Gặp điều kiện đúng đầu tiên thì chạy nhánh
đó và bỏ qua phần còn lại, nên nhiều nhất một nhánh được chạy.

## 2. switch

`switch` lấy một biểu thức, so sánh với từng `case` bằng `===`. Khi khớp, chạy
các lệnh từ `case` đó cho đến khi gặp `break`. `default` chạy khi không có `case`
nào khớp.

```js
switch (category) {
  case "B":
    price = 70;
    break;
  default:
    price = 50;
}
```

Hợp khi so một biến với vài giá trị cố định. Khi cần so lớn hơn, nhỏ hơn thì
dùng `if`.

## 3. Toán tử ba ngôi `?:`

`cond ? a : b`: nếu `cond` đúng lấy `a`, sai lấy `b`. Dùng để gán ngắn gọn thay
cho `if/else` đơn giản. Toán tử ba ngôi lồng nhau đọc khó, nên chỉ dùng cho nhánh
đơn giản; nhiều nhánh thì dùng `if / else if / else`.

## 4. Truthy/falsy làm điều kiện

`if (value)`: nếu `value` là falsy (`0`, `''`, `null`, `undefined`, `NaN`,
`false`) thì khối lệnh không chạy; nếu truthy thì chạy. Dùng khi muốn kiểm tra
"có giá trị hay không".

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất
cả.

## Ví dụ mẫu (I Do): `conditionals.js`

```js
let score = 85;
if (score >= 90) {
  console.log("A");
} else if (score >= 80) {
  console.log("B");
} else if (score >= 70) {
  console.log("C");
} else {
  console.log("D");
}

let category = "B";
let price;
switch (category) {
  case "A":
    price = 100;
    break;
  case "B":
    price = 70;
    break;
  default:
    price = 50;
}
console.log(price);

let age = 20;
let result = age >= 18 ? "đủ tuổi" : "chưa đủ tuổi";
console.log(result);

let x = 0;
let msg = x ? "truthy" : "falsy";
console.log(msg);
```

Kết quả:

```text
B
70
đủ tuổi
falsy
```

Vì sao viết thế này?

- Điều kiện xếp từ cao xuống thấp. `85 >= 90` sai, `85 >= 80` đúng nên in "B";
  `85 >= 70` cũng đúng nhưng không được xét tới.
- `switch` so sánh `category` với `"B"` bằng `===`, gán `price = 70`, `break` thoát.
- Chỉ có hai khả năng và cần gán một giá trị, nên dùng `?:` cho gọn. `age >= 18`
  là `true`, nên `result` là "đủ tuổi".
- `x = 0` là falsy, nên `msg` là "falsy".

## Cùng làm (We Do): `we_do_conditionals.js`

Yêu cầu: với `hour = 14`, gán cho `greeting` chữ "buổi sáng" nếu trước 12 giờ, "buổi
chiều" nếu từ 12 đến trước 18 giờ, còn lại là "buổi tối", rồi in `greeting`. Kết quả
cần đạt: `buổi chiều`. Chép khung dưới đây, điền các chỗ `____`, rồi chạy
`node we_do_conditionals.js`. Gợi ý: khi đã xuống tới nhánh thứ hai thì bạn biết
chắc điều gì về `hour`?

```js
let hour = 14;
let greeting;
if (hour < 12) {
  greeting = "buổi sáng";
} ____ (____) {
  greeting = "buổi chiều";
} ____ {
  greeting = "buổi tối";
}
console.log(greeting);
```

Đáp án (`we_do_conditionals.js`):

```js
let hour = 14;
let greeting;
if (hour < 12) {
  greeting = "buổi sáng";
} else if (hour < 18) {
  greeting = "buổi chiều";
} else {
  greeting = "buổi tối";
}
console.log(greeting);
```

Kết quả:

```text
buổi chiều
```

Nhánh thứ hai không cần viết `hour >= 12 && hour < 18`: xuống tới đây nghĩa là
`hour < 12` đã sai. Đổi `hour` thành `9` và `20` để thử hai nhánh còn lại.

## Tự làm (You Do)

1. **`you_do_1.js`** — với `quality = "tot"`, viết switch in "đạt tiêu chuẩn" nếu
   `quality` là "tot" hoặc "cao", ngược lại "không đạt". Kết quả: `đạt tiêu chuẩn`.

2. **`you_do_2.js`** — với `age = 16`, viết if/else in "đủ tuổi" nếu `age >=
   18`, ngược lại "chưa đủ tuổi". Kết quả: `chưa đủ tuổi`.

3. **`you_do_3.js`** — với `name = ""`, dùng toán tử ba ngôi gán `message` bằng `name`
   nếu có tên, ngược lại bằng `"khách"`, rồi in `message`. Kết quả: `khách`.

4. **`you_do_4.js`** — với `score = 65`, viết if/else if/else in "C" nếu
   `score >= 70`, "D" nếu `score >= 60`, ngược lại "F". Kết quả: `D`.

Đáp án các bài này nằm trong `code/` và được `run.sh` kiểm tra.

# Lỗi hay gặp

Mỗi lỗi/hiểu lầm dưới đây có file `broken_*.js` trong `code/`; `run.sh` chạy
và kiểm tra kết quả. Cả bốn đều không báo lỗi, chỉ chạy sai ý.

## 1. Quên `break` trong `switch`

Sai (`broken_switch_no_break.js`):

```js
let category = "B";
let price = 0;
switch (category) {
  case "B": price = 70;
  case "C": price = 50;
}
console.log(price);
```

Kết quả thật:

```text
50
```

Vì sao: không có `break`, JavaScript chạy tiếp case tiếp theo (fall-through),
nên `price` thành `70` rồi bị ghi đè thành `50`. Cách sửa: thêm `break` cuối mỗi
`case`.

## 2. Nghĩ `switch` khớp cả khi khác kiểu

Sai (`broken_switch_loose.js`):

```js
let x = "5";
switch (x) {
  case 5: console.log("khớp"); break;
  default: console.log("không khớp");
}
```

Kết quả thật:

```text
không khớp
```

Vì sao: `switch` so sánh bằng `===`, `"5"` (chuỗi) khác `5` (số). Cách
sửa: `switch (Number(x))`, hoặc viết `case "5":`.

## 3. Thứ tự điều kiện sai trong `if / else if`

Sai (`broken_order.js`):

```js
let score = 95;
if (score >= 60) { console.log("D"); }
else if (score >= 90) { console.log("A"); }
```

Kết quả thật:

```text
D
```

Vì sao: các điều kiện được kiểm tra từ trên xuống. Với `score = 95`, `score >= 60`
đã đúng nên in "D", nhánh `score >= 90` không bao giờ chạy.
JavaScript lấy điều kiện đúng đầu tiên, không tìm điều kiện khớp nhất. Cách sửa:
đặt `score >= 90` trước `score >= 60`.

## 4. Gán thay vì so sánh: `if (x = 5)`

Sai (`broken_assign.js`):

```js
let x = 0;
if (x = 5) { console.log("chạy"); }
console.log("x =", x);
```

Kết quả thật:

```text
chạy
x = 5
```

Vì sao: `x = 5` là gán, không phải so sánh. `x` trở thành 5 (truthy), nên khối
lệnh luôn chạy, và giá trị cũ của `x` bị mất. Cách sửa: `if (x === 5)`. Khai báo
`x` bằng `const` cũng giúp lộ lỗi này, vì phép gán sẽ báo `TypeError`.

# Tóm tắt

- `if / else if / else`: xét từ trên xuống, chạy nhánh đúng đầu tiên; với `>=`,
  đặt mốc cao trước.
- `switch`: so sánh `===`, cần `break` để tránh fall-through, `default` mặc định.
- `cond ? a : b`: nhánh ngắn gọn, chỉ dùng đơn giản; lồng nhau đọc khó.
- Truthy/falsy: `0`, `''`, `null`, `undefined`, `NaN`, `false` không chạy `if`.
- `=` là gán, `===` là so sánh; đừng dùng `=` trong điều kiện `if`.

Bài tiếp theo: `008-loops` — vòng lặp `for`, `while`, `for...of`, `break`/`continue`.
