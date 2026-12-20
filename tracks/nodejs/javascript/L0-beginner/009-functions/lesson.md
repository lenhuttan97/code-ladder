---
title: "Hàm"
track: nodejs/javascript
level: L0
prereqs:
  - tracks/nodejs/javascript/L0-beginner/008-loops
status: verified
scene3d: null
sources:
  - https://javascript.info/function-basics  # khai báo, gọi hàm, tham số, trả về, hàm mũi tên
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

Ở bài 008 bạn đã học vòng lặp. Bài này dạy hàm — gói một đoạn code lại để dùng lại nhiều lần.

**Tham số** là tên trong khai báo hàm (`ten` trong `function chao(ten)`); **đối số** là giá trị truyền khi gọi (`"Lan"` trong `chao("Lan")`).

## 1. Khai báo và gọi hàm

`function tenHam(cacThamSo) { ... }` khai báo hàm. Để dùng, gọi `tenHam(cacDoiSo)`. Mọi hàm chỉ chạy khi được gọi.

```js
function chao(ten) {
  console.log("Xin chào, " + ten);
}
```

## 2. Tham số và giá trị trả về

Hàm nhận tham số, xử lý, rồi dùng `return` để trả về kết quả. Không có `return` thì trả về `undefined`.

```js
function cong(a, b) {
  return a + b;
}
```

## 3. Tham số mặc định

Có thể gán giá trị mặc định cho tham số: `function ten(a = giaTriMacDinh)`. Khi gọi không truyền đối số, giá trị mặc định được dùng.

```js
function chaoMacDinh(ten = "bạn") {
  console.log("Xin chào, " + ten);
}
```

## 4. Hàm mũi tên (arrow function)

Viết ngắn gọn hơn: `(thamSo) => bieuThuc`. Nếu dùng ngoặc nhọn `{ }`, phải tự viết `return`; không ngoặc thì biểu thức được trả về.

```js
const nhan = (a, b) => a * b;
const chia = (a, b) => { return a / b; };
```

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất
cả.

## Ví dụ mẫu (I Do): `functions.js`

```js
function chao(ten) {
  console.log("Xin chào, " + ten);
}
chao("Lan");

function cong(a, b) {
  return a + b;
}
console.log(cong(2, 3));

function chuoiDai(s) {
  return s.length;
}
console.log(chuoiDai("tôi yêu javascript"));

function chaoMacDinh(ten = "bạn") {
  console.log("Xin chào, " + ten);
}
chaoMacDinh();
chaoMacDinh("Lan");

const nhan = (a, b) => a * b;
console.log(nhan(3, 4));

const hoa = (cau) => cau.toUpperCase();
console.log(hoa("toi"));

console.log(cong);
```

Kết quả:

```text
Xin chào, Lan
5
19
Xin chào, bạn
Xin chào, Lan
12
TOI
[Function: cong]
```

Vì sao viết thế này?

- `chao("Lan")` gọi hàm `chao` với đối số `"Lan"`, in "Xin chào, Lan".
- `cong(2, 3)` trả về `5`; `chuoiDai("tôi yêu javascript")` trả về `19`.
- `chaoMacDinh()` dùng giá trị mặc định `"bạn"`; `chaoMacDinh("Lan")` dùng `"Lan"`.
- `nhan(3, 4)` trả về `12`; `hoa("toi")` dùng `toUpperCase()` trả về `"TOI"`.
- `console.log(cong)` in tham chiếu hàm, không gọi nó.

## Cùng làm (We Do): `we_do_functions.js`

Yêu cầu: viết hàm `dienTichChuNhat(rong, dai)` trả về `rong * dai`, rồi gọi
với `rong = 4`, `dai = 6` và in kết quả. Kết quả cần đạt: `24`. Điền vào hai
chỗ trống sau, chạy `node we_do_functions.js`. Gợi ý: dùng `return rong * dai`.

```js
function dienTichChuNhat(rong, dai) {
  ____ ____;
}
console.log(dienTichChuNhat(4, 6));
```

Đáp án (`we_do_functions.js`):

```js
function dienTichChuNhat(rong, dai) {
  return rong * dai;
}
console.log(dienTichChuNhat(4, 6));
```

Kết quả:

```text
24
```

## Tự làm (You Do)

1. **`you_do_1.js`** — viết hàm `chia(a, b)` trả về `a / b`, gọi với `10, 2`,
   in kết quả. Kết quả: `5`.

2. **`you_do_2.js`** — viết hàm `vietHoa(chuoi)` trả về chuỗi viết hoa bằng
   `toUpperCase()`, gọi với `"toi"` và in. Kết quả: `TOI`.

3. **`you_do_3.js`** — viết hàm mũi tên `luong = () => 100`, gọi và in. Kết
   quả: `100`.

4. **`you_do_4.js`** — viết hàm `batThuong(ten = "khach")` in "Xin chào, " +
   ten, gọi không tham số và gọi có tham số "Lan". Kết quả: `Xin chào, khách`
   và `Xin chào, Lan`.

Giải pháp các bài này nằm trong `code/` và được `run.sh` kiểm tra.

# Lỗi hay gặp

Mỗi lỗi/hiểu lầm dưới đây có file `broken_*.js` trong `code/`; `run.sh` chạy
thử và xác nhận kết quả thực.

## 1. Khai báo hàm gọi trước được, const arrow không

Sai (`broken_arrow_tdz.js`):

```js
console.log(xin(5));
function xin(ten) {
  return "chao " + ten;
}
try {
  console.log(tinh(2, 3));
} catch (e) {
  console.log(e.name + ": " + e.message);
}
const tinh = (a, b) => a + b;
```

Kết quả thật:

```text
chao 5
ReferenceError: Cannot access 'tinh' before initialization
```

Lưu ý: `try { ... } catch (e) { ... }` bắt lỗi để chương trình in ra thông báo thay vì dừng; bạn chưa cần học kỹ, chỉ cần đọc kết quả.

Vì sao: hàm khai báo `function` được JavaScript đọc trước khi chạy (hoisting), gọi trước khai báo vẫn chạy. Nhưng `const` tạo ràng buộc, hàm mũi tên `tinh` chưa khởi tạo khi gọi nên báo `ReferenceError`. Hiểu lầm: nghĩ gọi hàm bất cứ ở đâu được. Cách dùng: khai báo trước khi gọi.

## 2. Hàm không có return

Sai (`broken_no_return.js`):

```js
function nhan(a, b) {
  a * b;
}
console.log(nhan(3, 4));
```

Kết quả thật:

```text
undefined
```

Vì sao: hàm không có `return`, trả về `undefined`. Hiểu lầm: nghĩ hàm trả về `a * b`. Cách dùng: thêm `return a * b;`.

## 3. Quên ngoặc khi gọi hàm

Sai (`broken_forgot_parens.js`):

```js
function cong(a, b) {
  return a + b;
}
console.log(cong);
```

Kết quả thật:

```text
[Function: cong]
```

Vì sao: `cong` (không ngoặc) in tham chiếu hàm, không gọi nó. `cong(2, 3)` mới gọi và trả về `5`. Hiểu lầm: nghĩ `console.log(cong)` chạy hàm. Cách dùng: luôn dùng `cong(...)` với ngoặc.

# Tóm tắt

- `function ten(cacThamSo) { ... }` khai báo hàm, gọi bằng `ten(cacDoiSo)`; tham số ≠ đối số.
- `return` trả về kết quả; không có `return` trả về `undefined`.
- Tham số mặc định được dùng khi gọi không truyền đối số.
- Hàm mũi tên `(a, b) => a * b` viết ngắn gọn; dùng `{ }` thì phải tự viết `return`; phải khai báo trước khi gọi.
- Luôn dùng `ten(...)` với ngoặc để gọi hàm; `ten` alone in ra tham chiếu hàm.

Bài tiếp theo: `010-project-calculator` — máy tính dòng lệnh.
