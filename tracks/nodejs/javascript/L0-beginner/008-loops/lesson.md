---
title: "Vòng lặp"
track: nodejs/javascript
level: L0
prereqs:
  - tracks/nodejs/javascript/L0-beginner/007-conditionals
status: verified
scene3d: null
sources:
  - https://javascript.info/while-for  # vòng lặp for, while, break/continue
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...of  # lặp qua mảng và chuỗi
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết vòng lặp `for` để lặp một số lần cố định.
- Viết vòng lặp `while` để lặp khi điều kiện còn đúng.
- Dùng `for...of` để lặp qua từng phần tử của mảng hoặc từng ký tự của chuỗi.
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

`while (điều kiện)` lặp khi điều kiện còn đúng. Bạn phải tự thay đổi biến trong
điều kiện ở bên trong khối lệnh.

- `while (n > 0)` với `n` giảm từ 3: lặp khi `n` là 3, 2, 1.

Quên thay đổi `n` thì điều kiện đúng mãi và chương trình không dừng (vòng lặp vô
hạn). Khi gặp, bấm `Ctrl + C` trong terminal để tắt.

## 3. Vòng lặp `for...of`

**Mảng** (array) là một danh sách giá trị viết trong `[ ]`, ví dụ
`["táo", "xoài"]`. Bài 011 học kỹ; ở đây bạn chỉ cần đi qua từng phần tử.

- `for (const fruit of ["táo", "xoài"])` lặp qua "táo", rồi "xoài".
- `for (const letter of "ab")` lặp qua "a", rồi "b".

## 4. `break` và `continue`

- `break` thoát hoàn toàn vòng lặp ngay lập tức.
- `continue` bỏ qua phần còn lại của lần lặp hiện tại, nhảy đến lần tiếp theo.

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất
cả.

## Ví dụ mẫu (I Do): `loops.js`

File có bốn phần, mỗi phần kèm kết quả ngay bên dưới.

Phần 1, `for`:

```js
for (let i = 1; i <= 3; i++) {
  console.log("i =", i);
}
```

```text
i = 1
i = 2
i = 3
```

Biết trước cần chạy 3 lần nên dùng `for`: biến đếm, điều kiện và bước nằm chung
một dòng, dễ kiểm tra.

Phần 2, `while`:

```js
let n = 3;
while (n > 0) {
  console.log("n =", n);
  n--;
}
```

```text
n = 3
n = 2
n = 1
```

`n--` làm `n` tiến dần tới lúc `n > 0` sai. Bỏ dòng này thì vòng lặp chạy mãi.

Phần 3, `for...of`:

```js
const fruits = ["táo", "xoài"];
for (const fruit of fruits) {
  console.log("quả:", fruit);
}

for (const letter of "ab") {
  console.log("chữ:", letter);
}
```

```text
quả: táo
quả: xoài
chữ: a
chữ: b
```

Ta cần từng phần tử, không cần vị trí của nó, nên `for...of` gọn hơn `for`. Mỗi
lượt có một biến `fruit` mới nên dùng `const` được.

Phần 4, `break` và `continue`:

```js
for (let i = 1; i <= 5; i++) {
  if (i === 3) {
    break;
  }
  console.log("break:", i);
}

for (let i = 1; i <= 3; i++) {
  if (i === 2) {
    continue;
  }
  console.log("continue:", i);
}
```

```text
break: 1
break: 2
continue: 1
continue: 3
```

`break` ở `i = 3` kết thúc cả vòng lặp nên 4 và 5 không được xét. `continue` ở
`i = 2` chỉ bỏ lượt đó, vòng lặp vẫn đi tiếp tới 3.

## Cùng làm (We Do): `we_do_loops.js`

Yêu cầu: tính tổng các số từ 1 đến `limit` với `limit = 5`, rồi in tổng một lần. Kết
quả cần đạt: `15`. Chép khung dưới đây, điền các chỗ `____`, rồi chạy
`node we_do_loops.js`. Gợi ý: trước khi cộng số nào, tổng là bao nhiêu? Số 5 có
được cộng không?

```js
const limit = 5;
let sum = ____;
for (let i = 1; i ____ limit; i++) {
  sum ____ i;
}
console.log(sum);
```

Đáp án (`we_do_loops.js`):

```js
const limit = 5;
let sum = 0;
for (let i = 1; i <= limit; i++) {
  sum += i;
}
console.log(sum);
```

Kết quả:

```text
15
```

Ra `10` nghĩa là bạn dừng ở 4 (dùng `<`). Muốn nhìn từng bước, thêm
`console.log(i, sum);` vào trong vòng lặp.

## Tự làm (You Do)

1. **`you_do_1.js`** — viết `while` in từ 3 xuống 1 (3, 2, 1). Kết quả: `3`,
   `2`, `1`.

2. **`you_do_2.js`** — dùng `for...of` qua chuỗi `"xyz"`, in từng ký tự. Kết
   quả: `x`, `y`, `z`.

3. **`you_do_3.js`** — viết `for` in số chẵn từ 2 đến 6 (2, 4, 6). Kết quả:
   `2`, `4`, `6`.

4. **`you_do_4.js`** — trong vòng lặp từ 1 đến 5, thoát bằng `break` khi i bằng
   3; kiểm tra trước, in i sau. Kết quả: `1`, `2`.

Đáp án các bài này nằm trong `code/` và được `run.sh` kiểm tra.

# Lỗi hay gặp

Mỗi lỗi/hiểu lầm dưới đây có file `broken_*.js` trong `code/`; `run.sh` chạy
và kiểm tra kết quả.

## 1. Lặp thiếu một lần (off-by-one)

Sai (`broken_loop_boundary.js`):

```js
for (let i = 1; i < 5; i++) { console.log("bo:", i); }
```

Kết quả thật:

```text
bo: 1
bo: 2
bo: 3
bo: 4
```

Vì sao: `i < 5` lặp khi i là 1, 2, 3, 4 (4 lần), không lặp khi i bằng 5. Cách
sửa: dùng `i <= 5` nếu muốn lặp đến 5.

## 2. Nhầm `break` và `continue`

Sai (`broken_break_continue.js`):

```js
for (let i = 1; i <= 4; i++) { if (i === 2) { break; } console.log("br:", i); }
```

Kết quả thật:

```text
br: 1
```

Vì sao: `break` khi i bằng 2 thoát toàn bộ vòng lặp, chỉ in "br: 1". Cách sửa:
dùng `continue` nếu chỉ muốn bỏ qua lần hiện tại; khi đó in 1, 3, 4.

## 3. Lặp thêm một lần vì `<=`

Sai (`broken_loop_extra.js`):

```js
for (let i = 0; i <= 3; i++) { console.log("bo2:", i); }
```

Kết quả thật:

```text
bo2: 0
bo2: 1
bo2: 2
bo2: 3
```

Vì sao: `i <= 3` với i bắt đầu từ 0 lặp 4 lần (0, 1, 2, 3), không phải 3 lần. Cách
sửa: đếm từ 0 thì dùng `i < 3` để lặp 3 lần.

# Tóm tắt

- `for`: lặp số lần cố định; thứ tự chạy là khởi tạo → kiểm tra điều kiện →
  chạy khối lệnh → bước → kiểm tra lại.
- `while`: lặp khi điều kiện đúng; phải tự thay đổi biến, nếu không sẽ lặp vô hạn
  (tắt bằng `Ctrl + C`).
- `for...of`: lặp qua từng phần tử của mảng hoặc từng ký tự của chuỗi.
- `break`: thoát toàn bộ vòng lặp; `continue`: bỏ qua lần hiện tại.

Bài tiếp theo: `009-functions` — khai báo, gọi hàm, tham số mặc định, giá trị
trả về.
