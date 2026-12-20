---
title: "Vòng lặp"
track: nodejs/javascript
level: L0
prereqs:
  - tracks/nodejs/javascript/L0-beginner/007-conditionals
status: verified
scene3d: null
sources:
  - https://javascript.info/while-for  # vòng lặp for, while, for...of, break/continue
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết vòng lặp `for` để lặp một số lần cố định.
- Viết vòng lặp `while` để lặp khi điều kiện còn đúng.
- Dùng `for...of` để lặp qua từng phần tử của mảng hằng hoặc chuỗi.
- Dùng `break`/`continue` để thoát hoặc bỏ qua một lần lặp.

# Giải thích

Ở bài 007 bạn đã học rẽ nhánh. Bài này dạy lặp lại — cần cho việc xử lý nhiều
giá trị mà không phải viết từng dòng code.

## 1. Vòng lặp `for`

`for (khởi tạo; điều kiện; bước)` gồm ba phần:

- khởi tạo: chạy một lần trước khi vòng lặp bắt đầu.
- điều kiện: kiểm tra trước mỗi lần lặp; nếu sai, vòng lặp dừng.
- bước: chạy sau mỗi lần lặp, thường dùng để thay đổi biến đếm.

Ví dụ `for (let i = 1; i <= 3; i++)` chạy theo thứ tự:

- khởi tạo: `i = 1` (chạy 1 lần)
- kiểm tra: `i <= 3` là `true` → chạy khối lệnh, in ra `i = 1`
- bước: `i++` → `i = 2`
- kiểm tra lại: `i <= 3` là `true` → in ra `i = 2`
- bước: `i++` → `i = 3`
- kiểm tra lại: `i <= 3` là `true` → in ra `i = 3`
- bước: `i++` → `i = 4`
- kiểm tra lại: `i <= 3` là `false` → dừng

Vậy vòng lặp này in ra 3 lần: `i = 1`, `i = 2`, `i = 3`.

## 2. Vòng lặp `while`

`while (điều kiện)` lặp khi điều kiện đúng. Bạn tự thay đổi biến điều kiện
bên trong, nếu không vòng lặp sẽ không bao giờ dừng.

- `while (n < 3)` với n tăng từ 0: lặp khi n là 0, 1, 2.

## 3. Vòng lặp `for...of`

`for (let x of chuỗi)` lặp qua từng phần tử của một mảng hằng hoặc từng ký
tự của một chuỗi.

- `for (let qua of ["táo", "xoài"])` lặp qua "táo", rồi "xoài".
- `for (let chu of "ab")` lặp qua "a", rồi "b".

## 4. `break` và `continue`

- `break` thoát hoàn toàn vòng lặp ngay lập tức.
- `continue` bỏ qua phần còn lại của lần lặp hiện tại, nhảy đến lần tiếp theo.

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất
cả.

## Ví dụ mẫu (I Do): `loops.js`

```js
for (let i = 1; i <= 3; i++) { console.log("i=", i); }

let n = 0;
while (n < 3) { console.log("n=", n); n++; }

let fruits = ["táo", "xoài"];
for (let qua of fruits) { console.log("qua:", qua); }

for (let chu of "ab") { console.log("chu:", chu); }

for (let i = 1; i <= 5; i++) { if (i === 3) { break; } console.log("b:", i); }

for (let i = 1; i <= 3; i++) { if (i === 2) { continue; } console.log("c:", i); }
```

Kết quả:

```text
i= 1
i= 2
i= 3
n= 0
n= 1
n= 2
qua: táo
qua: xoài
chu: a
chu: b
b: 1
b: 2
c: 1
c: 3
```

Vì sao viết thế này?

- `for` lặp i từ 1 đến 3, mỗi lần in "i=".
- `while` lặp khi n < 3, sau mỗi lần n tăng 1, dừng khi n là 3.
- `for...of` qua mảng `fruits` in từng quả; qua chuỗi `"ab"` in từng ký tự.
- `break` khi i bằng 3 thoát luôn, nên chỉ in "b: 1", "b: 2".
- `continue` khi i bằng 2 bỏ qua, nên bỏ qua "c: 2", chỉ in "c: 1", "c: 3".

## Cùng làm (We Do): `we_do_loops.js`

Yêu cầu: với `so = 5`, viết vòng lặp `for` in từ 1 đến `so`. Kết quả cần đạt:
`1`, `2`, `3`, `4`, `5`. Điền vào hai chỗ trống sau, chạy
`node we_do_loops.js`. Gợi ý: điều kiện lặp là i <= so, bước là i++.

```js
let so = 5;
for (let i = ____; i ____ so; i++) { console.log(i); }
```

Đáp án (`we_do_loops.js`):

```js
let so = 5;
for (let i = 1; i <= so; i++) { console.log(i); }
```

Kết quả:

```text
1
2
3
4
5
```

## Tự làm (You Do)

1. **`you_do_1.js`** — viết `while` in từ 3 xuống 1 (3, 2, 1). Kết quả: `3`,
   `2`, `1`.

2. **`you_do_2.js`** — dùng `for...of` qua chuỗi `"xyz"`, in từng ký tự. Kết
   quả: `x`, `y`, `z`.

3. **`you_do_3.js`** — viết `for` in số chẵn từ 2 đến 6 (2, 4, 6). Kết quả:
   `2`, `4`, `6`.

4. **`you_do_4.js`** — dùng `break` để thoát khi i bằng 3 trong vòng lặp từ 1
   đến 5, in i trước khi kiểm tra. Kết quả: `1`, `2`.

Giải pháp các bài này nằm trong `code/` và được `run.sh` kiểm tra.

# Lỗi hay gặp

Mỗi lỗi/hiểu lầm dưới đây có file `broken_*.js` trong `code/`; `run.sh` chạy
thử và xác nhận kết quả thực.

## 1. Lặp thiếu một lần (off-by-one)

Sai (`broken_loop_boundary.js`):

```js
for (let i = 1; i < 5; i++) { console.log("bo:", i); }
```

Kết quả thực:

```text
bo: 1
bo: 2
bo: 3
bo: 4
```

Vì sao: `i < 5` lặp khi i là 1, 2, 3, 4 (4 lần), không lặp khi i bằng 5. Hiểu
lầm: nghĩ lặp 5 lần (1 đến 5). Cách dùng: dùng `i <= 5` nếu muốn lặp đến 5.

## 2. Nhầm `break` và `continue`

Sai (`broken_break_continue.js`):

```js
for (let i = 1; i <= 4; i++) { if (i === 2) { break; } console.log("br:", i); }
```

Kết quả thực:

```text
br: 1
```

Vì sao: `break` khi i bằng 2 thoát toàn bộ vòng lặp, chỉ in "br: 1". Hiểu lầm:
nghĩ `break` chỉ bỏ qua lần hiện tại (đó là việc của `continue`). Cách dùng:
dùng `continue` nếu chỉ muốn bỏ qua lần hiện tại.

## 3. Lặp thêm một lần vì `<=`

Sai (`broken_loop_extra.js`):

```js
for (let i = 0; i <= 3; i++) { console.log("bo2:", i); }
```

Kết quả thực:

```text
bo2: 0
bo2: 1
bo2: 2
bo2: 3
```

Vì sao: `i <= 3` với i bắt đầu từ 0 lặp 4 lần (0, 1, 2, 3), không phải 3 lần. Hiểu
lầm: nghĩ `<= 3` nghĩa là lặp 3 lần. Cách dùng: dùng `i < 3` nếu muốn lặp 3 lần
từ 0, hoặc `i <= 2`.

# Tóm tắt

- `for`: lặp số lần cố định; thứ tự chạy là khởi tạo → kiểm tra điều kiện →
  chạy khối lệnh → bước → kiểm tra lại.
- `while`: lặp khi điều kiện đúng, tự thay đổi biến để vòng lặp dừng.
- `for...of`: lặp qua từng phần tử của mảng hằng hoặc chuỗi.
- `break`: thoát toàn bộ vòng lặp; `continue`: bỏ qua lần hiện tại.

Bài tiếp theo: `009-functions` — khai báo, gọi hàm, tham số mặc định, giá trị
trả về.
