---
title: "Mã_nhai dự án: máy tính dòng lệnh"
track: nodejs/javascript
level: L0
prereqs:
  - tracks/nodejs/javascript/L0-beginner/001-hello-world
  - tracks/nodejs/javascript/L0-beginner/002-variables
  - tracks/nodejs/javascript/L0-beginner/003-data-types
  - tracks/nodejs/javascript/L0-beginner/004-type-conversion
  - tracks/nodejs/javascript/L0-beginner/005-operators
  - tracks/nodejs/javascript/L0-beginner/006-comparison-logic
  - tracks/nodejs/javascript/L0-beginner/007-conditionals
  - tracks/nodejs/javascript/L0-beginner/008-loops
  - tracks/nodejs/javascript/L0-beginner/009-functions
status: verified
scene3d: null
sources:
  - https://javascript.info/function-basics  # khai báo, gọi hàm, tham số, trả về
  - https://nodejs.org/docs/latest-v22.x/api/process.html#processargv  # process.argv đọc đối số dòng lệnh
video:
  youtube: null
  tiktok: null
---
# Mục tiêu

Sau bài này, người học làm được:
- Viết chương trình JavaScript đọc đối số từ `process.argv`.
- Dùng `Number()` để ép chuỗi đối số sang số.
- Viết 3 hàm nhỏ: `parse`, `calc`, `formatResult`.
- Xử lý lỗi bằng `if` (chia cho 0, không phải số, thiếu đối số), không dùng `try/catch`.

# Giải thích

Bài 001–009 đã học biến, kiểu dữ liệu, toán tử, rẽ nhánh, vòng lặp và hàm.

## 1. `process.argv` — đọc đối số dòng lệnh

Khi chạy `node calc.js 6 + 3`, `process.argv` là:
`[".../node", ".../calc.js", "6", "+", "3"]`. `[2]`, `[3]`, `[4]` là ba đối số
(số đầu, phép toán, số thứ hai). Mảng là bài L1 011; chỉ cần lấy theo vị trí
từ 0.
## 2. `Number()` trên đối số

Tất cả đối số từ `process.argv` là chuỗi. Dùng `Number()` để ép sang số.
`Number("abc")` trả về `NaN` (không phải số), và `1 / 0` trong JS trả về
`Infinity` (không báo lỗi), nên chương trình phải tự kiểm tra `b === 0` trước
khi chia.
## 3. Ba hàm nhỏ: `parse`, `calc`, `formatResult`

- `parse(text)`: dùng `Number(text)` để ép chuỗi sang số.
- `calc(a, op, b)`: dùng `if / else if` chọn phép toán, kiểm tra `b === 0` trước
  khi chia. Trả về một số, hoặc một chuỗi thông báo lỗi (`"Lỗi: chia cho 0"`).
- `formatResult(result)`: định dạng chuỗi in ra `"Kết quả: <giá trị>"`.

**Tham số** là tên trong khai báo (`a`, `op`, `b` trong `calc`); **đối số** là
giá trị truyền khi gọi (`calc(10, "/", 0)`).
## 4. Xử lý lỗi bằng `if` (chưa học `try/catch`)

- Thiếu đối số: `process.argv[2]` là `undefined`.
- Không phải số: `Number.isNaN(...)` là `true`.
- Chia cho 0: kiểm tra `b === 0` trước khi chia, in `"Lỗi: chia cho 0"`.
- `typeof ketQua === "string"` (bài 003) phân biệt lỗi (chuỗi) với kết quả (số).

# Ví dụ

File `calc.js` nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## I Do — ví dụ mẫu: `calc.js`

```js
function parse(text) {
  return Number(text);
}

function calc(a, op, b) {
  if (op === "+") {
    return a + b;
  } else if (op === "-") {
    return a - b;
  } else if (op === "*") {
    return a * b;
  } else if (op === "/") {
    if (b === 0) {
      return "Lỗi: chia cho 0";
    }
    return a / b;
  } else if (op === "%") {
    if (b === 0) {
      return "Lỗi: chia cho 0";
    }
    return a % b;
  } else {
    return "Lỗi: phép toán không hỗ trợ";
  }
}

function formatResult(result) {
  return "Kết quả: " + result;
}

const aStr = process.argv[2];
const op = process.argv[3];
const bStr = process.argv[4];

if (aStr === undefined || op === undefined || bStr === undefined) {
  console.log("Lỗi: cần 3 đối số (số phép_tính số), ví dụ: node calc.js 6 + 3");
} else {
  const a = parse(aStr);
  const b = parse(bStr);
  if (Number.isNaN(a) || Number.isNaN(b)) {
    console.log("Lỗi: đối số không phải số");
  } else {
    const ketQua = calc(a, op, b);
    if (typeof ketQua === "string") {
      console.log(ketQua);
    } else {
      console.log(formatResult(ketQua));
    }
  }
}
```

**Vì sao viết thế này?**

- `process.argv[2]`, `[3]`, `[4]` lấy ba đối số theo vị trí.
- `Number()` ép chuỗi thành số; `Number("abc")` thành `NaN`; `1 / 0` là `Infinity`.

## Cùng làm (We Do): `we_do_calc.js`

Yêu cầu: điền vào 2 chỗ trống trong hàm `calc` để kiểm tra chia cho 0, rồi chạy
`node we_do_calc.js 10 / 4` → `Kết quả: 2.5`; `node we_do_calc.js 8 / 0` →
`Lỗi: chia cho 0`. Gợi ý: dùng `b === 0` và trả về `"Lỗi: chia cho 0"`.

```js
function calc(a, op, b) {
  if (op === "+") {
    return a + b;
  } else if (op === "-") {
    return a - b;
  } else if (op === "*") {
    return a * b;
  } else if (op === "/") {
    if (b ____ 0) {      // BẠN ĐIỀN 1: so sánh b bằng 0
      return ____;       // BẠN ĐIỀN 2: thông báo lỗi
    }
    return a / b;
  } else if (op === "%") {
    if (b === 0) {
      return "Lỗi: chia cho 0";
    }
    return a % b;
  } else {
    return "Lỗi: phép toán không hỗ trợ";
  }
}
```

Đáp án (file `we_do_calc.js` trong `code/` đã điền đầy đủ):

- BẠN ĐIỀN 1: `===`
- BẠN ĐIỀN 2: `"Lỗi: chia cho 0"`

## Tự làm (You Do)

1. **`you_do_1.js`** — thêm phép lũy thừa `^`. Chạy `node you_do_1.js 2 ^ 5`
   → `Kết quả: 32`.
2. **`you_do_2.js`** — định dạng đầu ra `"a op b = kết quả"`. Chạy
   `node you_do_2.js 6 + 3` → `6 + 3 = 9`.
3. **`you_do_3.js`** — thêm phép lấy dư `%`. Chạy `node you_do_3.js 10 % 3`
   → `Kết quả: 1`.
4. **`you_do_4.js`** — viết hàm `laSo(x)` kiểm tra số trước khi tính. Chạy
   `node you_do_4.js 6 + 3` → `Kết quả: 9`.

Giải pháp các bài này nằm trong `code/` và được `run.sh` kiểm tra.

# Lỗi hay gặp

## 1. Chia cho 0 không kiểm tra → `Infinity`

Sai (`broken_div0.js`):

```js
function calc(a, op, b) {
  if (op === "/") {
    return a / b;   // không kiểm tra b === 0
  }
  return a + b;
}

console.log("10 / 0 =", calc(10, "/", 0));
```

Kết quả thật:

```text
10 / 0 = Infinity
```

Vì sao: `10 / 0` trong JS là `Infinity`, không báo lỗi. Nếu không kiểm tra
`b === 0`, in `Infinity` thay vì thông báo lỗi. Cách dùng: kiểm tra `b === 0`
trước khi chia.

## 2. Đối số không phải số → `NaN`

Sai (`broken_nan.js`):

```js
console.log(Number("abc"));
```

Kết quả thật:

```text
NaN
```

Vì sao: `Number("abc")` là `NaN`. Các phép tính với `NaN` đều cho `NaN`. Cách
dùng: kiểm tra `Number.isNaN(...)` trước khi tính.

## 3. Thiếu đối số → `undefined`

Sai (`broken_missing_args.js`):

```js
console.log(process.argv[2]);
```

Chạy `node broken_missing_args.js` (không truyền đối số):

```text
undefined
```

Vì sao: `process.argv[2]` là `undefined` khi không có đối số. Cách dùng: kiểm tra
`aStr === undefined` trước khi dùng.

## 4. Phép `*` trong shell phải được đặt trong dấu nháy

Chạy `node calc.js 6 * 3` (không đặt dấu nháy quanh `*`) trong thư mục có 2 tập tin
`a.txt`, `b.txt`: shell mở rộng `*` thành `a.txt b.txt`, chương trình nhận
`6 a.txt b.txt 3` và báo:

```text
Lỗi: đối số không phải số
```

Vì sao: `Number("a.txt")` là `NaN`. Cách dùng: luôn đặt `*` trong dấu nháy,
`node calc.js 6 '*' 3`.

# Tóm tắt

- `process.argv` đọc đối số dòng lệnh; lấy 3 đối số bằng
  `process.argv[2]`, `[3]`, `[4]` (mảng là bài L1 011).
- `Number()` ép chuỗi sang số; `Number("abc")` là `NaN`; `1 / 0` là `Infinity`.
- 3 hàm nhỏ: `parse` (ép kiểu), `calc` (chọn phép toán), `formatResult` (in ra).
- Xử lý lỗi bằng `if`: thiếu đối số, không phải số, chia cho 0 (không dùng
  `try/catch`).
- Phép `*` trong shell phải được đặt trong dấu nháy (`node calc.js 6 '*' 3`).

Bài này kết thúc khóa L0 nodejs/javascript; bài kế tiếp: L1 011-arrays.
