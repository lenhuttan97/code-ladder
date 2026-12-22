---
title: "Hàm bậc cao: map, filter, reduce, forEach"
track: nodejs/javascript
level: L1
prereqs:
  - tracks/nodejs/javascript/L1-junior/012-array-methods
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/map
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/filter
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/reduce
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đưa một hàm vào hàm khác làm đối số.
- Biến đổi mảng bằng `map`, lọc bằng `filter`, gộp thành một giá trị bằng `reduce`.
- Nối các bước thành một chuỗi dễ đọc.
- Chọn giữa các phương thức này và vòng lặp thường.

# Giải thích

Bài 012 đã đưa hàm vào `find` và `sort`. Hàm nhận hàm khác làm đối số gọi là **hàm bậc cao** (higher-order function); hàm được đưa vào gọi là **callback**. Ba phương thức dưới đây thay cho ba kiểu vòng lặp ta viết đi viết lại.

## 1. `map`: đổi từng phần tử

`prices.map((price) => price * 2)` trả về mảng mới **cùng độ dài**, mỗi phần tử là kết quả của callback.

## 2. `filter`: giữ lại một phần

`scores.filter((score) => score >= 5)` trả về mảng mới gồm các phần tử mà callback trả về đúng. Phần tử giữ nguyên, chỉ số lượng thay đổi.

## 3. `reduce`: gộp thành một giá trị

```js
const total = [3, 5, 2].reduce((sum, n) => sum + n, 0);
```

Callback nhận giá trị **đang tích lũy** và phần tử hiện tại, trả về giá trị tích lũy mới. `0` ở cuối là giá trị ban đầu:

| Phần tử | `sum` trước | trả về |
|---|---|---|
| 3 | 0 | 3 |
| 5 | 3 | 8 |
| 2 | 8 | 10 |

Luôn ghi giá trị ban đầu. Thiếu nó, mảng rỗng sẽ báo lỗi.

## 4. `forEach`: chỉ làm, không trả về

`forEach` gọi callback cho từng phần tử và trả về `undefined`. Dùng để in hoặc ghi. Không `break` được; cần dừng sớm thì dùng `for...of`.

## Chọn cái nào

Đọc tên là hiểu ý định: `map` là đổi, `filter` là lọc. `reduce` với phép gộp phức tạp thường khó đọc hơn một vòng `for...of`; khi đó hãy dùng vòng lặp.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `cart.js`

```js
const prices = [120000, 45000, 300000, 80000];

const discounted = prices.map((price) => price * 0.9);
console.log(discounted);

const expensive = prices.filter((price) => price >= 100000);
console.log(expensive);

const total = prices.reduce((sum, price) => sum + price, 0);
console.log("Tổng:", total);

const expensiveTotal = prices
  .filter((price) => price >= 100000)
  .map((price) => price * 0.9)
  .reduce((sum, price) => sum + price, 0);
console.log("Món đắt sau giảm:", expensiveTotal);

prices.forEach((price, index) => console.log(`${index + 1}. ${price}`));
```

Kết quả:

```text
[ 108000, 40500, 270000, 72000 ]
[ 120000, 300000 ]
Tổng: 545000
Món đắt sau giảm: 378000
1. 120000
2. 45000
3. 300000
4. 80000
```

Vì sao viết thế này?

- Mỗi phương thức trả về mảng mới, nên nối tiếp được bằng dấu chấm. Đọc từ trên xuống: lọc món đắt, giảm giá, cộng lại.
- Lọc trước rồi mới đổi: ít phần tử phải tính hơn, và điều kiện so với giá **gốc**.
- `prices` không hề thay đổi sau năm lệnh.
- Callback nhận thêm vị trí ở tham số thứ hai khi cần.

## Cùng làm (We Do): `we_do_names.js`

Yêu cầu: từ mảng tên lộn xộn, bỏ chuỗi rỗng, cắt khoảng trắng thừa; rồi tính tổng số ký tự của các tên còn lại.

Điền các chỗ trống. Gợi ý: `"  ".trim()` là chuỗi rỗng, vậy nên cắt trước hay lọc trước?

```js
const raw = [" Lan ", "", "Minh", "   "];

const names = raw
  .____((name) => name.trim())
  .____((name) => ____);

const letters = names.reduce((____) => ____, ____);
```

Đáp án (`we_do_names.js`):

```js
const raw = [" Lan ", "", "Minh", "   "];

const names = raw
  .map((name) => name.trim())
  .filter((name) => name !== "");

const letters = names.reduce((sum, name) => sum + name.length, 0);

console.log(names, letters);
```

Kết quả:

```text
[ 'Lan', 'Minh' ] 7
```

Lọc trước thì `"   "` khác chuỗi rỗng nên lọt qua, rồi mới bị cắt thành rỗng. Ở đây `sum` là số còn `name` là chuỗi: hai tham số của `reduce` không cần cùng kiểu.

## Tự làm (You Do)

1. **`you_do_1_lengths.js`** — từ `["ổi", "chuối", "cam"]`, tạo mảng độ dài. Kết quả: `[ 2, 5, 3 ]`.
2. **`you_do_2_even_squares.js`** — tổng bình phương các số chẵn của `[1, 2, 3, 4]`. Kết quả: `20`.
3. **`you_do_3_my_map.js`** — tự viết `myMap(items, change)` bằng `for...of`. Thử với `[1, 2, 3]` và hàm nhân 10. Kết quả: `[ 10, 20, 30 ]`.
4. **`you_do_4_longest.js`** — dùng `reduce` tìm từ dài nhất trong `["ổi", "chuối", "cam"]`. Kết quả: `chuối`.

# Lỗi hay gặp

## 1. Quên `return` khi callback có ngoặc nhọn

Đoạn này ra toàn `undefined` (`wrong_no_return.js`):

```js
console.log([1, 2].map((n) => { n * 2; }));
```

Kết quả:

```text
[ undefined, undefined ]
```

Vì sao: có `{ }` thì phải tự `return` (bài 009). Cách sửa: `(n) => n * 2`.

## 2. `reduce` trên mảng rỗng mà thiếu giá trị ban đầu

Sai (`broken_reduce_empty.js`):

```js
console.log([].reduce((sum, n) => sum + n));
```

Lỗi thật:

```text
TypeError: Reduce of empty array with no initial value
```

Vì sao: không có phần tử nào để bắt đầu. Cách sửa: thêm `0` ở cuối.

## 3. Đưa thẳng `parseInt` vào `map`

Đoạn này đổi sai số (`wrong_parse_int.js`):

```js
console.log(["10", "10", "10"].map(parseInt));
console.log(["10", "10", "10"].map(Number));
```

Kết quả:

```text
[ 10, NaN, 2 ]
[ 10, 10, 10 ]
```

Vì sao: `map` đưa vào cả vị trí, mà `parseInt` hiểu tham số thứ hai là **cơ số**: cơ số 1 không hợp lệ, `"10"` trong cơ số 2 là 2. Cách sửa: `Number`, hoặc `(text) => parseInt(text, 10)`.

# Tóm tắt

- `map`: cùng số lượng, đổi giá trị. `filter`: giữ giá trị, đổi số lượng. `reduce`: thành một giá trị.
- Cả ba không sửa mảng gốc và nối tiếp được.
- `reduce` luôn có giá trị ban đầu.
- `forEach` không trả về gì; cần dừng sớm thì `for...of`.

Bài tiếp theo: `014-project-grade-report` — ghép ba bài về mảng thành bảng điểm.
