---
title: "Object: dữ liệu có tên"
track: nodejs/javascript
level: L1
prereqs:
  - tracks/nodejs/javascript/L1-junior/014-project-grade-report
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/entries
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Optional_chaining
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tạo object, đọc, thêm, sửa, xóa thuộc tính.
- Chọn giữa `obj.name` và `obj[key]`.
- Viết phương thức dùng `this`.
- Duyệt object bằng `Object.keys`, `Object.values`, `Object.entries`.

# Giải thích

Bài 014 lưu học sinh thành `["Lan", [9, 8]]` và phải nhớ vị trí nào là gì. **Object** cho mỗi phần dữ liệu một cái tên.

## 1. Tạo và truy cập

```js
const student = { name: "Lan", age: 20 };
```

Mỗi cặp `tên: giá trị` là một **thuộc tính** (property). Đọc `student.name`; gán `student.age = 21` để sửa, hoặc thêm nếu chưa có; `delete student.age` để xóa. Đọc thuộc tính không có thì nhận `undefined`, giống mảng.

Biến trùng tên thuộc tính thì viết gọn: `{ name, age }` thay cho `{ name: name, age: age }`.

## 2. Dấu chấm hay ngoặc vuông

- `student.name`: khi biết trước tên thuộc tính lúc viết code.
- `student[key]`: khi tên nằm trong **biến**, hoặc có ký tự đặc biệt như `prices["trà đá"]`.

`student.key` tìm đúng thuộc tính tên là `"key"`, không phải tên chứa trong biến `key`.

## 3. Phương thức và `this`

Thuộc tính có giá trị là hàm gọi là **phương thức**. Khi gọi `cart.total()`, `this` bên trong là `cart`, object đứng trước dấu chấm. Viết phương thức dạng `total() { ... }`, **không** dùng hàm mũi tên, vì hàm mũi tên không có `this` riêng.

## 4. Duyệt

| Lệnh | Trả về |
|---|---|
| `Object.keys(o)` | mảng tên thuộc tính |
| `Object.values(o)` | mảng giá trị |
| `Object.entries(o)` | mảng các cặp `[tên, giá trị]` |

Kết quả là mảng, nên dùng tiếp được `map`, `filter`, `reduce`. Hỏi có thuộc tính hay không: `"name" in student` hoặc `Object.hasOwn(student, "name")`.

## 5. Đường đi có thể đứt

`order.customer.phone` báo lỗi khi `customer` là `undefined`. `order.customer?.phone` dừng lại và cho `undefined`. `??` cho giá trị thay thế: `order.customer?.phone ?? "chưa có"`.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `cart.js`

```js
const cart = {
  customer: { name: "Lan" },
  items: [],

  add(name, price, quantity) {
    this.items.push({ name, price, quantity });
  },

  total() {
    return this.items.reduce((sum, item) => sum + item.price * item.quantity, 0);
  },
};

cart.add("bút", 5000, 2);
cart.add("vở", 12000, 3);
console.log(cart.items);
console.log("Tổng:", cart.total());
console.log("Điện thoại:", cart.customer.phone ?? "chưa có");
console.log("Thành phố:", cart.customer.address?.city ?? "chưa có");
```

Kết quả:

```text
[
  { name: 'bút', price: 5000, quantity: 2 },
  { name: 'vở', price: 12000, quantity: 3 }
]
Tổng: 46000
Điện thoại: chưa có
Thành phố: chưa có
```

Vì sao viết thế này?

- `item.price * item.quantity` đọc hiểu ngay, không như `item[1] * item[2]`.
- `add` và `total` nằm cùng dữ liệu; chỗ gọi không cần biết giỏ lưu ra sao.
- Trong `total`, hàm mũi tên đưa vào `reduce` dùng được `this` của `total` bên ngoài. Đó là lúc hàm mũi tên có lợi.
- `cart.customer.address` là `undefined`; thiếu `?.` thì đọc `.city` sẽ báo lỗi.

## Cùng làm (We Do): `we_do_count.js`

Yêu cầu: đếm số lần xuất hiện của mỗi món, trả về object; rồi in các món gọi từ 2 lần trở lên.

Điền các chỗ trống. Gợi ý: tên món nằm trong biến, và lần đầu gặp thì chưa có thuộc tính.

```js
function countItems(items) {
  const counts = {};
  for (const item of items) {
    counts____ = (counts____ ____ 0) + 1;
  }
  return counts;
}

const counts = countItems(["phở", "bún", "phở"]);
const popular = Object.____(counts)
  .filter(([name, count]) => ____)
  .map(____);
```

Đáp án (`we_do_count.js`):

```js
function countItems(items) {
  const counts = {};
  for (const item of items) {
    counts[item] = (counts[item] ?? 0) + 1;
  }
  return counts;
}

const counts = countItems(["phở", "bún", "phở"]);
const popular = Object.entries(counts)
  .filter(([name, count]) => count >= 2)
  .map(([name]) => name);

console.log(counts, popular);
```

Kết quả:

```text
{ 'phở': 2, 'bún': 1 } [ 'phở' ]
```

`undefined ?? 0` cho 0 nên lần đầu thành 1. Viết `counts.item` thì mọi món dồn vào một thuộc tính tên `"item"`.

## Tự làm (You Do)

1. **`you_do_1_book.js`** — object `book` có `title`, `pages`, `read` (số trang đã đọc) và phương thức `progress()` trả về phần trăm làm tròn. 50 trên 200 trang. Kết quả: `25%`.
2. **`you_do_2_max_price.js`** — từ `{ trà: 15000, "cà phê": 45000, sữa: 32000 }`, in tên món đắt nhất. Kết quả: `cà phê`.
3. **`you_do_3_group.js`** — gom `[{ name: "Lan", city: "Huế" }, { name: "Minh", city: "Vinh" }, { name: "Hoa", city: "Huế" }]` theo thành phố, giá trị là mảng tên. Kết quả: `{ 'Huế': [ 'Lan', 'Hoa' ], Vinh: [ 'Minh' ] }`.

# Lỗi hay gặp

## 1. Đọc thuộc tính của `undefined`

Sai (`broken_undefined_property.js`):

```js
const order = { id: 1 };
console.log(order.customer.name);
```

Lỗi thật:

```text
TypeError: Cannot read properties of undefined (reading 'name')
```

Vì sao: `order.customer` không có. Thông báo nói đang đọc `name` của thứ gì đó là `undefined`, vậy hãy xem phần **trước** `.name`. Cách sửa: `order.customer?.name` nếu thiếu là chuyện bình thường; nếu không, tìm vì sao dữ liệu thiếu.

## 2. Hàm mũi tên làm phương thức

Đoạn này không thấy dữ liệu của object (`wrong_arrow_method.js`):

```js
const user = {
  name: "Lan",
  hello: () => `Chào ${this?.name}`,
};
console.log(user.hello());
```

Kết quả:

```text
Chào undefined
```

Vì sao: hàm mũi tên lấy `this` của nơi nó được viết, không phải `user`. Cách sửa: `hello() { return ... }`.

## 3. So sánh hai object

Đoạn này luôn cho `false` (`wrong_compare.js`):

```js
console.log({ x: 1 } === { x: 1 });
```

Kết quả:

```text
false
```

Vì sao: `===` hỏi có phải cùng một object không, giống mảng ở bài 011. Cách sửa: so từng thuộc tính cần quan tâm, ví dụ `a.id === b.id`.

# Tóm tắt

- `{ tên: giá trị }`; `.name` khi biết tên, `[key]` khi tên nằm trong biến.
- Thuộc tính không có cho `undefined`; `?.` và `??` xử lý đường đi có thể đứt.
- Phương thức viết `ten() { }`, dùng `this`.
- `Object.entries` đổi object thành mảng cặp để dùng `map`, `filter`.

Bài tiếp theo: `016-destructuring-spread` — tách và gộp object, mảng.
