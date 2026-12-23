---
title: "Mini-project: máy tính dòng lệnh"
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

- Viết chương trình JavaScript đọc đối số dòng lệnh từ `process.argv`.
- Chuyển đối số từ chuỗi sang số và phát hiện đối số không phải số.
- Chia chương trình thành ba hàm nhỏ: `parse`, `calc`, `formatResult`.
- Xử lý ba tình huống lỗi bằng `if`: thiếu đối số, không phải số, chia cho 0.

# Giải thích

Bài 001–009 đã dạy từng mảnh: biến, kiểu, toán tử, rẽ nhánh, vòng lặp, hàm. Bài
này ghép chúng thành một chương trình dùng được: gõ `node calc.js 6 + 3`, máy in
`Kết quả: 9`. Chỉ có một thứ mới là `process.argv`.

## 1. Đọc đối số dòng lệnh: `process.argv`

Những gì bạn gõ sau `node` được Node.js đặt vào mảng `process.argv`. Với
`node calc.js 6 + 3`:

| Vị trí | Giá trị |
|---|---|
| `process.argv[0]` | đường dẫn tới chương trình `node` |
| `process.argv[1]` | đường dẫn tới `calc.js` |
| `process.argv[2]` | `"6"` |
| `process.argv[3]` | `"+"` |
| `process.argv[4]` | `"3"` |

Vị trí đếm từ 0, nên phần bạn gõ bắt đầu ở `[2]`. Lấy một vị trí không có thì
được `undefined`. Mảng được học kỹ ở bài 011.

## 2. Đối số luôn là chuỗi

`"6" + "3"` là `"63"` (bài 004), nên phải gọi `Number()` trước khi tính. Người
dùng gõ `abc` thì `Number("abc")` là `NaN`; kiểm tra bằng `Number.isNaN(...)`.

## 3. Chia việc cho ba hàm

- `parse(text)`: chuỗi vào, số ra.
- `calc(a, op, b)`: chọn phép toán và tính. Khi không tính được, nó trả về một
  chuỗi thông báo lỗi.
- `formatResult(result)`: tạo dòng chữ để in ra.

Mỗi hàm làm một việc nên khi kết quả sai, bạn biết nên xem hàm nào. Phần còn lại
của file đọc đối số, kiểm tra, rồi gọi ba hàm này.

## 4. Kiểm tra trước, tính sau

Chương trình xét theo thứ tự: đủ đối số chưa, có phải số không, rồi mới tính.
`calc` tự xét trường hợp chia cho 0, vì JavaScript không báo lỗi mà cho
`Infinity`.

# Ví dụ

Các file dưới đây nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất
cả.

## Ví dụ mẫu (I Do): `calc.js`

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
  console.log("Lỗi: cần 3 đối số, ví dụ: node calc.js 6 + 3");
} else {
  const a = parse(aStr);
  const b = parse(bStr);
  if (Number.isNaN(a) || Number.isNaN(b)) {
    console.log("Lỗi: đối số không phải số");
  } else {
    const result = calc(a, op, b);
    if (typeof result === "string") {
      console.log(result);
    } else {
      console.log(formatResult(result));
    }
  }
}
```

Chạy thử:

```text
$ node calc.js 6 + 3
Kết quả: 9
$ node calc.js 10 / 4
Kết quả: 2.5
$ node calc.js 6 '*' 3
Kết quả: 18
$ node calc.js 10 / 0
Lỗi: chia cho 0
$ node calc.js abc + 2
Lỗi: đối số không phải số
$ node calc.js
Lỗi: cần 3 đối số, ví dụ: node calc.js 6 + 3
```

Vì sao viết thế này?

- `aStr`, `bStr` là chuỗi, `a`, `b` là số. Hai tên khác nhau để không nhầm cái
  nào đã chuyển.
- Kiểm tra `undefined` trên `aStr`, trước khi gọi `parse`. Sau khi chuyển thì
  `undefined` đã thành `NaN`, không phân biệt được "thiếu" với "gõ sai".
- `calc` trả về số khi tính được, chuỗi khi có lỗi. `typeof result === "string"`
  (bài 003) cho biết là trường hợp nào. Bài 027 có cách báo lỗi gọn hơn.
- `'*'` phải có dấu nháy, lý do ở mục "Lỗi hay gặp" số 4.

## Cùng làm (We Do): `we_do_bill.js`

Một chương trình nhỏ hơn nhưng cùng bộ khung: nhận giá và số lượng, in thành
tiền. Kết quả cần đạt:

```text
$ node we_do_bill.js 15000 4
Thành tiền: 60000 đồng
$ node we_do_bill.js 15000 abc
Lỗi: đối số không phải số
$ node we_do_bill.js 15000
Lỗi: cần giá và số lượng
```

Chép khung dưới đây, điền các chỗ `____`, rồi chạy cả ba lệnh trên. Gợi ý: giá
nằm ở vị trí 2 thì số lượng nằm ở đâu? Vị trí không có gì cho giá trị nào?

```js
function totalPrice(price, quantity) {
  ____ price * quantity;
}

const priceStr = process.argv[2];
const quantityStr = process.argv[____];

if (priceStr === ____ || quantityStr === ____) {
  console.log("Lỗi: cần giá và số lượng");
} else {
  const price = ____(priceStr);
  const quantity = ____(quantityStr);
  if (Number.isNaN(price) || Number.isNaN(quantity)) {
    console.log("Lỗi: đối số không phải số");
  } else {
    console.log("Thành tiền: " + totalPrice(price, quantity) + " đồng");
  }
}
```

Đáp án (`we_do_bill.js`):

```js
function totalPrice(price, quantity) {
  return price * quantity;
}

const priceStr = process.argv[2];
const quantityStr = process.argv[3];

if (priceStr === undefined || quantityStr === undefined) {
  console.log("Lỗi: cần giá và số lượng");
} else {
  const price = Number(priceStr);
  const quantity = Number(quantityStr);
  if (Number.isNaN(price) || Number.isNaN(quantity)) {
    console.log("Lỗi: đối số không phải số");
  } else {
    console.log("Thành tiền: " + totalPrice(price, quantity) + " đồng");
  }
}
```

Nếu lệnh thứ ba in "đối số không phải số", bạn đã kiểm tra `undefined` sau khi
chuyển kiểu.

## Tự làm (You Do)

Có thể chép `calc.js` ra file mới rồi sửa.

1. **`you_do_1.js`** — thêm phép lũy thừa, ký hiệu `^`. Chạy
   `node you_do_1.js 2 '^' 5` → `Kết quả: 32`.
2. **`you_do_2.js`** — in cả phép tính. Chạy `node you_do_2.js 6 + 3` →
   `6 + 3 = 9`.
3. **`you_do_3.js`** — thêm phép lấy dư `%`, có kiểm tra chia cho 0. Chạy
   `node you_do_3.js 10 % 3` → `Kết quả: 1`.
4. **`you_do_4.js`** — viết hàm `isNumber(x)` trả về `true` khi `x` không phải `NaN`,
   dùng nó thay cho `Number.isNaN(...)` ở phần kiểm tra. Chạy
   `node you_do_4.js 6 + 3` → `Kết quả: 9`, `node you_do_4.js 6 + ba` →
   `Lỗi: đối số không phải số`.

Đáp án các bài này nằm trong `code/` và được `run.sh` kiểm tra. Các file đáp án
chỉ giữ phép toán đang học cho ngắn.

# Lỗi hay gặp

## 1. Chia cho 0 mà không kiểm tra

Sai (`broken_div0.js`):

```js
function divide(a, b) {
  return a / b;
}

console.log("10 / 0 =", divide(10, 0));
```

Kết quả thật:

```text
10 / 0 = Infinity
```

Vì sao: với JavaScript, chia cho 0 không phải lỗi mà cho `Infinity`. Cách sửa:
xét `b === 0` trước khi chia và trả về thông báo.

## 2. Không kiểm tra đối số có phải số

Sai (`broken_nan.js`):

```js
const a = Number("abc");
console.log("Kết quả: " + (a + 2));
```

Kết quả thật:

```text
Kết quả: NaN
```

Vì sao: `Number("abc")` là `NaN`, và mọi phép tính với `NaN` đều cho `NaN`, nên
người dùng thấy một kết quả vô nghĩa thay vì lời nhắc. Cách sửa: kiểm tra
`Number.isNaN(a)` trước khi tính.

## 3. Quên trường hợp thiếu đối số

Sai (`broken_missing_args.js`), chạy `node broken_missing_args.js` không kèm gì:

```js
const text = process.argv[2];
console.log(text);
console.log(Number(text));
```

Kết quả thật:

```text
undefined
NaN
```

Vì sao: không có đối số thì `process.argv[2]` là `undefined`, chuyển sang số
thành `NaN`. Cách sửa: so `text === undefined` trước, để báo đúng là thiếu đối
số.

## 4. Gõ `*` không có dấu nháy

Sai: chạy `node calc.js 6 * 3` trong thư mục có hai file `a.txt` và `b.txt`.

Kết quả thật:

```text
Lỗi: đối số không phải số
```

Vì sao: trước khi chạy `node`, terminal của Linux và macOS thay `*` bằng tên mọi
file trong thư mục. Chương trình nhận `6 a.txt b.txt 3`, nên `op` là `"a.txt"`,
`bStr` là `"b.txt"`, và `Number("b.txt")` là `NaN`. Cách sửa: đặt trong dấu nháy,
`node calc.js 6 '*' 3`.

# Tóm tắt

- Đối số dòng lệnh nằm trong `process.argv`, bắt đầu từ `[2]`, và luôn là chuỗi.
- Thứ tự kiểm tra: thiếu đối số (`undefined`), không phải số (`NaN`), rồi mới
  tính.
- Chia cho 0 cho `Infinity`, chương trình phải tự kiểm tra.
- Mỗi hàm làm một việc: `parse` chuyển kiểu, `calc` tính, `formatResult` tạo dòng
  chữ.
- Đặt `*` trong dấu nháy khi gõ ở terminal.

Bạn đã học xong bậc L0. Bài tiếp theo, mở đầu bậc L1: `011-arrays` — tạo, sửa và
duyệt mảng.
