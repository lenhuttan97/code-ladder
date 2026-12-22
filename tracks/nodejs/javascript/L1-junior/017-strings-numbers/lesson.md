---
title: "Chuỗi và số: làm sạch, định dạng, làm tròn"
track: nodejs/javascript
level: L1
prereqs:
  - tracks/nodejs/javascript/L1-junior/015-objects
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Cắt, tìm, thay, tách chuỗi bằng phương thức có sẵn.
- Đổi chuỗi người dùng nhập thành số và phát hiện nhập sai.
- Làm tròn đúng kiểu và hiển thị tiền theo kiểu Việt Nam.
- Giải thích vì sao `0.1 + 0.2` không bằng `0.3`.

# Giải thích

Dữ liệu từ ô nhập, từ file, từ mạng gần như luôn là chuỗi: thừa dấu cách, lẫn hoa thường, số viết đủ kiểu. Bài này gom những công cụ làm sạch và hiển thị.

## 1. Chuỗi không sửa tại chỗ được

Mọi phương thức chuỗi trả về **chuỗi mới**. `text.trim()` mà không gán lại thì coi như chưa làm gì.

| Việc | Phương thức |
|---|---|
| bỏ khoảng trắng hai đầu | `trim()` |
| hoa, thường | `toUpperCase()`, `toLowerCase()` |
| có chứa, bắt đầu, kết thúc bằng | `includes()`, `startsWith()`, `endsWith()` |
| lấy một đoạn | `slice(start, end)` |
| thay | `replace()` (lần đầu tiên), `replaceAll()` |
| tách thành mảng | `split(",")` |
| thêm cho đủ độ dài | `padStart(2, "0")`, `padEnd(10)` |

## 2. Chuỗi thành số

- `Number("12.5")` cho `12.5`. Sai dạng thì cho `NaN`. Chú ý `Number("")` cho `0`.
- `parseInt("12px", 10)` đọc phần số ở **đầu** rồi dừng: `12`.

Kiểm tra bằng `Number.isNaN(x)`, hoặc `Number.isInteger(x)` khi cần số nguyên. So `x === NaN` luôn sai.

## 3. Làm tròn

`Math.round` (gần nhất), `Math.floor` (xuống), `Math.ceil` (lên), `Math.trunc` (bỏ phần lẻ). Hai chữ số thập phân để tính tiếp: `Math.round(x * 100) / 100`. `toFixed(2)` cho **chuỗi**, chỉ để hiển thị.

## 4. Số thập phân có sai số

JavaScript lưu số theo hệ nhị phân, và 0,1 không ghi chính xác được trong hệ đó, cũng như 1/3 không ghi hết được trong hệ thập phân. Tiền thì dùng số nguyên (đồng). So hai số thập phân thì xét hiệu có đủ nhỏ không.

## 5. Hiển thị theo ngôn ngữ

`(1250000).toLocaleString("vi-VN")` cho `1.250.000`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `clean_order.js`

```js
const line = "  Trà Đào ; 35.000đ ; 2 ";

const [rawName, rawPrice, rawQuantity] = line.split(";");
const name = rawName.trim().toLowerCase();
const price = Number(rawPrice.replaceAll(".", "").replace("đ", ""));
const quantity = parseInt(rawQuantity, 10);

console.log({ name, price, quantity });

const total = price * quantity;
console.log(`${name[0].toUpperCase()}${name.slice(1)}: ${total.toLocaleString("vi-VN")} đ`);

const orderId = 7;
console.log("Mã đơn:", `DH-${String(orderId).padStart(4, "0")}`);
console.log("Tiền mỗi người:", Math.ceil(total / 3));
```

Kết quả:

```text
{ name: 'trà đào', price: 35000, quantity: 2 }
Trà đào: 70.000 đ
Mã đơn: DH-0007
Tiền mỗi người: 23334
```

Vì sao viết thế này?

- Tách, rồi làm sạch từng phần, rồi mới tính. Từ dòng `console.log` đầu tiên trở đi, `price` chắc chắn là số.
- `replaceAll(".", "")` vì dấu chấm ở đây ngăn hàng nghìn. Bỏ sót bước này, `Number("35.000")` là 35.
- `Number` bỏ qua khoảng trắng hai đầu nên không cần `trim`.
- `Math.ceil` khi chia tiền: làm tròn xuống thì thu thiếu.

## Cùng làm (We Do): `we_do_parse_age.js`

Yêu cầu: `parseAge(text)` trả về số nguyên từ 0 tới 150, hoặc `null` nếu nhập sai (chữ, để trống, số lẻ, ngoài khoảng).

Điền các chỗ trống. Gợi ý: `Number("")` cho gì, và điều đó có đúng ý người dùng không?

```js
function parseAge(text) {
  const clean = ____;
  const age = ____;
  if (clean === "" || !____ || age < 0 || age > 150) {
    return ____;
  }
  return age;
}
```

Đáp án (`we_do_parse_age.js`):

```js
function parseAge(text) {
  const clean = text.trim();
  const age = Number(clean);
  if (clean === "" || !Number.isInteger(age) || age < 0 || age > 150) {
    return null;
  }
  return age;
}

console.log([" 20 ", "", "hai", "20.5", "200", "0"].map(parseAge));
```

Kết quả:

```text
[ 20, null, null, null, null, 0 ]
```

`Number.isInteger(NaN)` là `false` nên bắt luôn cả chữ. Dùng `parseInt` ở đây thì `"20abc"` lọt qua thành 20.

## Tự làm (You Do)

1. **`you_do_1_time.js`** — đổi số giây thành `mm:ss`. Với 65 và 600. Kết quả: `01:05`, `10:00`.
2. **`you_do_2_mask.js`** — che số điện thoại, chỉ hiện 3 số cuối. `"0901234567"`. Kết quả: `*******567`.
3. **`you_do_3_slug.js`** — đổi `"Học Lập Trình  JavaScript"` thành `hoc-lap-trinh-javascript`. Gợi ý: `normalize("NFD")` tách dấu khỏi chữ, rồi xóa bằng `.replace(/[\u0300-\u036f]/g, "")`; chữ `đ` phải thay riêng.
4. **`you_do_4_close.js`** — viết `isClose(a, b)` đúng khi hai số lệch nhau dưới một phần tỷ. So `0.1 + 0.2` với `0.3`. In cả `===` lẫn `isClose`. Kết quả: `false true`.

# Lỗi hay gặp

## 1. Quên nhận kết quả

Đoạn này không đổi gì (`wrong_ignored_result.js`):

```js
const name = "  lan ";
name.trim();
name.toUpperCase();
console.log(`[${name}]`);
```

Kết quả:

```text
[  lan ]
```

Vì sao: chuỗi không sửa tại chỗ, kết quả bị bỏ. Cách sửa: `const clean = name.trim().toUpperCase();`.

## 2. Cộng số với chuỗi nhập vào

Đoạn này nối thay vì cộng (`wrong_add_text.js`):

```js
const input = "5";
console.log(input + 1, input * 2, Number(input) + 1);
```

Kết quả:

```text
51 10 6
```

Vì sao: `+` với một chuỗi là nối; `*` thì tự đổi sang số nên lỗi chỉ lộ ra ở phép cộng. Cách sửa: đổi bằng `Number` ngay khi nhận.

## 3. So sánh với `NaN`

Đoạn này không bao giờ phát hiện được (`wrong_nan.js`):

```js
const age = Number("hai");
console.log(age === NaN, Number.isNaN(age));
```

Kết quả:

```text
false true
```

Vì sao: `NaN` không bằng gì cả, kể cả chính nó. Cách sửa: `Number.isNaN(age)`.

# Tóm tắt

- Phương thức chuỗi trả về chuỗi mới; phải gán lại.
- `Number` kiểm cả chuỗi, `parseInt` chỉ đọc phần đầu; kiểm bằng `Number.isNaN`.
- `toFixed` cho chuỗi; tính tiếp thì `Math.round(x * 100) / 100`.
- Tiền dùng số nguyên; hiển thị bằng `toLocaleString("vi-VN")`.

Bài tiếp theo: `018-json` — đổi object thành chuỗi và ngược lại.
