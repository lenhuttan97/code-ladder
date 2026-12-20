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
- Áp dụng truthy/falsy (từ bài 006) làm điều kiện trong `if`.

# Giải thích

Ở bài 006 bạn đã học so sánh (`===`, `>`...) và logic (`&&`, `||`, `??`). Bài này
dùng các biểu thức đó làm điều kiện để chương trình quyết định hành động.

## 1. if / else if / else

`if` kiểm tra điều kiện; nếu đúng thì chạy khối lệnh, không thì qua `else if`
hoặc `else`. Chỉ có một nhánh chạy, và các điều kiện được kiểm tra từ trên xuống,
ví dụ `if (diem >= 90) { ... } else if (diem >= 80) { ... } else { ... }`.

## 2. switch

`switch` lấy một biểu thức, so sánh với từng `case` bằng `===`. Khi khớp, chạy
các lệnh từ case đó cho đến khi gặp `break`. `default` chạy khi không có case
nào khớp, ví dụ `switch (loai) { case "B": gia = 70; break; default: gia = 50; }`.

## 3. Toán tử ba ngôi `?:`

`cond ? a : b`: nếu `cond` đúng lấy `a`, sai lấy `b`. Dùng để gán ngắn gọn thay
cho `if/else` đơn giản. Toán tử ba ngôi lồng nhau đọc khó, nên chỉ dùng cho nhánh
đơn giản; nhiều nhánh thì dùng `if / else if / else`.

## 4. Truthy/falsy làm điều kiện

`if (giaTri)`: nếu `giaTri` là falsy (`0`, `''`, `null`, `undefined`, `NaN`,
`false`) thì khối lệnh không chạy; nếu truthy thì chạy. Dùng khi muốn kiểm tra
"có giá trị hay không".

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất
cả.

## Ví dụ mẫu (I Do): `conditionals.js`

```js
let diem = 85;
if (diem >= 90) { console.log("A"); }
else if (diem >= 80) { console.log("B"); }
else if (diem >= 70) { console.log("C"); }
else { console.log("D"); }

let loai = "B";
let gia;
switch (loai) {
  case "A": gia = 100; break;
  case "B": gia = 70; break;
  default: gia = 50;
}
console.log(gia);

let tuoi = 20;
let ketQua = tuoi >= 18 ? "đủ tuổi" : "chưa đủ tuổi";
console.log(ketQua);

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

- `diem = 85` khớp nhánh `diem >= 80`, in "B"; các nhánh sau bị bỏ qua.
- `switch` so sánh `loai` với `"B"` bằng `===`, gán `gia = 70`, `break` thoát.
- `tuoi >= 18` là `true`, nên `ketQua` là "đủ tuổi".
- `x = 0` là falsy, nên `msg` là "falsy".

## Cùng làm (We Do): `we_do_conditionals.js`

Yêu cầu: với `gio = 14`, gán `chao` bằng toán tử ba ngôi: "buổi sáng" nếu
`gio < 12`, "buổi chiều" nếu `gio < 18`, ngược lại "buổi tối". Sau đó in
`chao`. Kết quả cần đạt: "buổi chiều". Điền vào hai chỗ trống sau, chạy
`node we_do_conditionals.js`. Gợi ý: sắp xếp các điều kiện từ bé đến lớn.

```js
let gio = 14;
let chao = gio ____ 12 ? "buổi sáng" : gio ____ 18 ? "buổi chiều" : "buổi tối";
console.log(chao);
```

Đáp án (`we_do_conditionals.js`):

```js
let gio = 14;
let chao = gio < 12 ? "buổi sáng" : gio < 18 ? "buổi chiều" : "buổi tối";
console.log(chao);
```

Kết quả:

```text
buổi chiều
```

## Tự làm (You Do)

1. **`you_do_1.js`** — với `hang = "tot"`, viết switch in "đạt tiêu chuẩn" nếu
   `hang` là "tot" hoặc "cao", ngược lại "không đạt". Kết quả: `đạt tiêu chuẩn`.

2. **`you_do_2.js`** — với `tuoi = 16`, viết if/else in "đủ tuổi" nếu `tuoi >=
   18`, ngược lại "chưa đủ tuổi". Kết quả: `chưa đủ tuổi`.

3. **`you_do_3.js`** — với `ten = ""`, viết `let thongBao = ten ? ten : "khách";
   in `thongBao`. Kết quả: `khách`.

4. **`you_do_4.js`** — với `diem = 65`, viết if/else if/else in "C" nếu
   `diem >= 70`, "D" nếu `diem >= 60`, ngược lại "F". Kết quả: `D`.

Giải pháp các bài này nằm trong `code/` và được `run.sh` kiểm tra.

# Lỗi hay gặp

Mỗi lỗi/hiểu lầm dưới đây có file `broken_*.js` trong `code/`; `run.sh` chạy
thử và xác nhận kết quả thực.

## 1. Quên `break` trong `switch`

Sai (`broken_switch_no_break.js`):

```js
let loai = "B";
let gia = 0;
switch (loai) {
  case "B": gia = 70;
  case "C": gia = 50;
}
console.log(gia);
```

Kết quả thực:

```text
50
```

Vì sao: không có `break`, JavaScript chạy tiếp case tiếp theo (fall-through),
nên `gia` cuối cùng là `50`. Hiểu lầm: nghĩ chỉ chạy case khớp. Cách dùng:
luôn thêm `break` sau mỗi case nếu không muốn fall-through.

## 2. Suy luận `switch` dùng `==` không phải `===`

Sai (`broken_switch_loose.js`):

```js
let x = "5";
switch (x) {
  case 5: console.log("khớp"); break;
  default: console.log("không khớp");
}
```

Kết quả thực:

```text
không khớp
```

Vì sao: `switch` so sánh bằng `===`, `"5"` (chuỗi) khác `5` (số). Hiểu lầm:
nghĩ `"5"` khớp `5`. Cách dùng: case phải cùng kiểu.

## 3. Thứ tự điều kiện sai trong `if / else if`

Sai (`broken_order.js`):

```js
let diem = 95;
if (diem >= 60) { console.log("D"); }
else if (diem >= 90) { console.log("A"); }
```

Kết quả thực:

```text
D
```

Vì sao: các điều kiện được kiểm tra từ trên xuống. Với `diem = 95`, `diem >= 60`
đã đúng nên in "D", nhánh `diem >= 90` không bao giờ chạy. Hiểu lầm: nghĩ
JavaScript tìm điều kiện lớn nhất khớp. Cách dùng: đặt điều kiện lớn hơn trước,
ví dụ `diem >= 90` trước `diem >= 60`.

## 4. Gán thay vì so sánh: `if (x = 5)`

Sai (`broken_assign.js`):

```js
let x = 0;
if (x = 5) { console.log("chay"); }
console.log("x =", x);
```

Kết quả thực:

```text
chay
x = 5
```

Vì sao: `x = 5` là gán, không phải so sánh. `x` trở thành 5 (truthy), nên khối
lệnh luôn chạy. Hiểu lầm: nghĩ `if (x = 5)` kiểm tra `x` bằng 5. Cách dùng:
dùng `x === 5` để so sánh.

# Tóm tắt

- `if / else if / else`: một nhánh chạy, điều kiện kiểm tra từ trên xuống — đặt
  điều kiện lớn hơn trước.
- `switch`: so sánh `===`, cần `break` để tránh fall-through, `default` mặc định.
- `cond ? a : b`: nhánh ngắn gọn, chỉ dùng đơn giản; lồng nhau đọc khó.
- Truthy/falsy: `0`, `''`, `null`, `undefined`, `NaN`, `false` không chạy `if`.
- `=` là gán, `===` là so sánh; đừng dùng `=` trong điều kiện `if`.

Bài tiếp theo: `008-loops` — vòng lặp `for`, `while`, `for...of`, `break`/`continue`.
