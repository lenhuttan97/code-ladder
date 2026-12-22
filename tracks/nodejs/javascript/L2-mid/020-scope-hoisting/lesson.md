---
title: "Phạm vi và hoisting: tên biến sống ở đâu, từ lúc nào"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L1-junior/019-project-contact-book
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Glossary/Hoisting
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let  # temporal dead zone
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Strict_mode
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chỉ ra một biến dùng được ở những dòng nào, dựa vào scope khối, scope hàm và scope ngoài cùng.
2. Dự đoán kết quả khi hai biến trùng tên ở hai scope khác nhau.
3. Giải thích vì sao gọi `function` trước dòng khai báo thì được, còn dùng `let`, `const` trước thì lỗi.
4. Sửa lỗi `Cannot access ... before initialization`.

# Giải thích

Ở bài 009 và 013 bạn đã viết hàm, và hàm lồng trong hàm. Khi chương trình dài ra, câu hỏi hay gặp là: "ở dòng này, tên `price` trỏ tới cái nào?". Hai khái niệm trả lời câu hỏi đó: **scope** (ở đâu) và **hoisting** (từ lúc
nào).

## Scope: vùng nhìn thấy được

**Scope** là vùng code mà một tên có hiệu lực.

- **Scope khối**: biến `let`, `const` khai báo trong `{ ... }` chỉ sống trong khối đó.
- **Scope hàm**: tham số và biến khai báo trong hàm không nhìn thấy được từ bên ngoài.
- **Scope ngoài cùng của file**: khai báo ngoài mọi hàm, mọi nơi trong file đều thấy.

Khi gặp một tên, JavaScript tìm trong scope hiện tại, không có thì ra scope bao ngoài, cứ thế cho tới ngoài cùng. Giống như nhìn qua kính một chiều: bên trong nhìn ra được, bên ngoài không nhìn vào được.

## Hoisting: tên được đăng ký trước

Trước khi chạy một scope, JavaScript đăng ký mọi tên được khai báo trong đó. Mỗi loại khai báo khác nhau ở giá trị lúc mới đăng ký:

| Khai báo | Dùng trước dòng khai báo |
|---|---|
| `function f() {}` | chạy bình thường |
| `let`, `const`, `class` | `ReferenceError` |
| `var` | `undefined`, không báo lỗi |

Khoảng từ đầu scope tới dòng khai báo `let` hay `const` gọi là **temporal dead zone**: tên đã có, nhưng chưa được chạm vào.

# Ví dụ

## Ví dụ mẫu (I Do)

### Từng lớp scope

```javascript
const shop = 'Tiệm trà';

function sell(quantity) {
  const price = 30000;
  if (quantity >= 3) {
    const discount = 5000;
    console.log(shop, quantity * (price - discount));
  }
  console.log('discount outside the block:', typeof discount);
}

sell(3);
console.log('price outside the function:', typeof price);
```

Kết quả của `demo.js`:

```
Tiệm trà 75000
discount outside the block: undefined
price outside the function: undefined
```

- Trong `if` thấy được cả `shop`, `quantity`, `price` lẫn `discount`: nhìn từ trong ra ngoài.
- Ra khỏi `if` thì `discount` không còn. `typeof` với một tên không tồn tại trả về `'undefined'` thay vì báo lỗi, nên ta dùng nó để kiểm tra.

### Dùng trước khi khai báo

```javascript
console.log(greet('Lan'));

function greet(name) {
  return `Chào ${name}`;
}

console.log('var before its line:', city);
var city = 'Huế';

try {
  console.log(age);
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
let age = 20;

try {
  add(1, 2);
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
const add = (a, b) => a + b;
console.log(add(1, 2));
```

Kết quả của `hoisting.js`:

```
Chào Lan
var before its line: undefined
ReferenceError: Cannot access 'age' before initialization
ReferenceError: Cannot access 'add' before initialization
3
```

- `greet` gọi được trước vì khai báo `function` được đăng ký **cả thân hàm**.
- `city` cho `undefined` rồi chạy tiếp. Lỗi im lặng kiểu này là lý do bài 002 khuyên tránh `var`.
- `add` là `const` chứa một hàm mũi tên, nên theo quy tắc của `const`.

### Trùng tên

```javascript
const level = 'outer';

{
  const level = 'inner';
  console.log(level);
}
console.log(level);
```

Kết quả của `shadowing.js`:

```
inner
outer
```

Biến bên trong **che** (shadow) biến bên ngoài cùng tên. Biến bên ngoài không đổi. Che tên là hợp lệ nhưng dễ gây nhầm, nên đặt tên khác nhau khi có thể.

## Cùng làm (We Do): tính trung bình

Đoạn này lỗi vì `total` khai báo sai chỗ:

```js
function average(scores) {
  for (const score of scores) {
    let total = 0;
    total += score;
  }
  return total / scores.length;
}
```

1. `return` có nhìn thấy `total` không? Vì sao?
2. Giả sử nhìn thấy, `total` có cộng dồn được không?
3. Sửa bằng cách chuyển ____ lên ____.

Gợi ý: biến phải sống lâu bằng việc cần nó. Việc cộng dồn kéo dài qua mấy vòng lặp?

Đáp án: `total` thuộc khối của `for`, nên `return` không thấy; và mỗi vòng tạo một `total` mới bằng 0. Chuyển dòng khai báo lên trước vòng lặp (`we_do.js`):

```javascript
function average(scores) {
  let total = 0;
  for (const score of scores) {
    total += score;
  }
  return total / scores.length;
}

console.log(average([8, 9, 7]));
```

```
8
```

## Tự làm (You Do)

Đoán kết quả hoặc sửa code trước khi mở lời giải trong `code/`.

1. `you_do_1.js`: có `const status = 'ready'` ở ngoài, và trong hàm `report` có `const status = 'working'`. In `report()` rồi in `status`. Kết quả là gì?
2. `you_do_2.js`: viết `shippingFee(total)`: phí 30000, miễn phí từ 200000. Biến `fee` phải khai báo ở đâu để `return` thấy nó?
3. `you_do_3.js`: sắp xếp file sao cho `main()` ở **đầu** file, các hàm phụ ở dưới. Phải dùng `function` hay hàm mũi tên?

Kết quả của bài 1:

```
working ready
```

Lời giải bài 3:

```javascript
main();

function main() {
  console.log(format(double(21)));
}

function double(n) {
  return n * 2;
}

function format(n) {
  return `Kết quả: ${n}`;
}
```

Cách sắp xếp này cho người đọc thấy ý chính trước, chi tiết sau.

# Lỗi hay gặp

```javascript
for (var i = 0; i < 2; i += 1) {
  var message = `step ${i}`;
}
console.log('var leaks out of the block:', i, message);

const name = 'Lan';
function show() {
  try {
    console.log(name);
  } catch (error) {
    console.log(`${error.name}: ${error.message}`);
  }
  const unused = name;
  return unused;
}
show();

function broken() {
  try {
    console.log(name);
    let name = 'Minh';
    return name;
  } catch (error) {
    console.log(`${error.name}: ${error.message}`);
  }
}
broken();

function forgotDeclaration() {
  counter = 1;
}
forgotDeclaration();
console.log('became global:', globalThis.counter);
```

Kết quả của `misconceptions.js`:

```
var leaks out of the block: 2 step 1
Lan
ReferenceError: Cannot access 'name' before initialization
became global: 1
```

1. **`var` không theo khối.** `i` và `message` vẫn sống sau vòng `for`. `let` thì không.
2. **Tưởng biến ngoài sẽ được dùng tạm.** Trong `broken`, có `let name` ở dưới, nên **cả khối** coi `name` là biến bên trong. Dòng `console.log` rơi vào temporal dead zone và báo lỗi, dù bên ngoài có `name`.
3. **Quên khai báo.** `counter = 1` tạo ra một biến toàn cục. Trong module (bài 026) hoặc khi có `'use strict'` ở đầu file, dòng này báo `ReferenceError` ngay.

# Tóm tắt

- Tên được tìm từ scope trong ra scope ngoài.
- `let` và `const` sống trong khối `{ }` gần nhất.
- `function` dùng được trước dòng khai báo; `let`, `const` thì không.
- Khai báo biến ở scope nhỏ nhất đủ dùng.

Bài tiếp theo: `021-closures`, khi hàm vẫn nhớ scope đã sinh ra nó.
