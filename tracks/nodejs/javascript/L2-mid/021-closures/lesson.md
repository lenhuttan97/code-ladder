---
title: "Closure: hàm nhớ nơi nó được sinh ra"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/020-scope-hoisting
status: verified
scene3d: null
sources:
  - https://javascript.info/closure
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích closure là gì bằng một ví dụ bộ đếm.
2. Dùng closure để giữ trạng thái riêng mà bên ngoài không sửa được.
3. Viết hàm tạo ra hàm khác, có sẵn cấu hình.
4. Dự đoán kết quả khi hàm được tạo trong vòng lặp với `var` và với `let`.

# Giải thích

Bài 020 nói hàm bên trong nhìn thấy biến của hàm bên ngoài. Vậy khi hàm bên ngoài đã chạy xong thì sao? Biến của nó đáng lẽ phải biến mất.

Nhưng nếu hàm bên trong được trả ra ngoài và còn dùng tới biến đó, JavaScript **giữ biến lại**. Hàm cùng với những biến nó còn nhớ gọi là **closure**.

Hãy tưởng tượng một người đi làm xa mang theo chìa khóa nhà cũ. Ngôi nhà vẫn còn đó vì vẫn có người giữ chìa, và người khác không có chìa thì không vào được.

Hai điều cần nhớ:

- Closure nhớ **chính biến đó**, không phải bản chụp giá trị lúc tạo.
- Mỗi lần gọi hàm bên ngoài tạo ra một bộ biến **mới**, nên các closure không ảnh hưởng nhau.

# Ví dụ

## Ví dụ mẫu (I Do)

### Bộ đếm có trạng thái riêng

```javascript
function createCounter() {
  let count = 0;
  return () => {
    count += 1;
    return count;
  };
}

const visits = createCounter();
const orders = createCounter();

console.log(visits(), visits(), visits());
console.log(orders());
console.log('count from outside:', typeof count);
```

Kết quả của `demo.js`:

```
1 2 3
1
count from outside: undefined
```

- `count` nằm trong `createCounter`, đã chạy xong từ lâu, nhưng vẫn tăng qua mỗi lần gọi.
- `visits` và `orders` đến từ hai lần gọi khác nhau, nên có hai biến `count` khác nhau.
- Bên ngoài không có cách nào đặt lại `count`. Chỉ có thể gọi hàm.

### Hàm được cấu hình sẵn

```javascript
function createDiscount(percent) {
  return (price) => price - (price * percent) / 100;
}

const memberPrice = createDiscount(10);
const salePrice = createDiscount(50);

console.log(memberPrice(200000), salePrice(200000));
console.log([10000, 20000].map(createDiscount(20)));
```

Kết quả của `configure.js`:

```
180000 100000
[ 8000, 16000 ]
```

`createDiscount(10)` trả về một hàm đã nhớ `percent = 10`. Nhờ vậy, hàm nhận một tham số này đưa thẳng vào `map` được.

### Nhớ biến, không nhớ giá trị

```javascript
let name = 'Lan';
const greet = () => `Chào ${name}`;

console.log(greet());
name = 'Minh';
console.log(greet());
```

Kết quả của `live_variable.js`:

```
Chào Lan
Chào Minh
```

## Cùng làm (We Do): tài khoản không sửa trộm được

```js
function createAccount(initialBalance) {
  let balance = ____;
  return {
    deposit(amount) {
      ____;
    },
    getBalance() {
      return ____;
    },
  };
}

const account = createAccount(100);
account.deposit(50);
account.balance = 1000000;
console.log(account.getBalance()); // ____
```

Gợi ý: `account.balance = ...` tạo ra một thuộc tính của object. Nó có phải là biến `balance` trong closure không?

Đáp án (`we_do.js`):

```javascript
function createAccount(initialBalance) {
  let balance = initialBalance;
  return {
    deposit(amount) {
      balance += amount;
    },
    getBalance() {
      return balance;
    },
  };
}

const account = createAccount(100);
account.deposit(50);
account.balance = 1000000;
console.log(account.getBalance());
```

```
150
```

## Tự làm (You Do)

Lời giải nằm trong `code/`.

1. `you_do_1.js`: `once(fn)` trả về hàm chỉ chạy `fn` **một lần**; các lần sau trả về kết quả cũ. Hợp cho việc kết nối hay khởi tạo.
2. `you_do_2.js`: `memoize(fn)` nhớ kết quả theo tham số, để không tính lại. Cần nhớ gì trong closure?
3. `you_do_3.js`: `createIdGenerator('DH')` trả về hàm sinh `DH-001`, `DH-002`, ...

Lời giải bài 1:

```javascript
function once(fn) {
  let called = false;
  let result;
  return (...args) => {
    if (!called) {
      called = true;
      result = fn(...args);
    }
    return result;
  };
}

const connect = once((host) => {
  console.log('connecting to', host);
  return `connection:${host}`;
});

console.log(connect('db'));
console.log(connect('other'));
```

```
connecting to db
connection:db
connection:db
```

Dòng `connecting to` chỉ xuất hiện một lần. `(...args)` gom mọi tham số lại để chuyển cho `fn`.

# Lỗi hay gặp

```javascript
const withVar = [];
for (var i = 0; i < 3; i += 1) {
  withVar.push(() => i);
}
console.log('var:', withVar.map((fn) => fn()));

const withLet = [];
for (let j = 0; j < 3; j += 1) {
  withLet.push(() => j);
}
console.log('let:', withLet.map((fn) => fn()));

let shared = 0;
const createBadCounter = () => () => (shared += 1);
const a = createBadCounter();
const b = createBadCounter();
a();
a();
console.log('shared state:', b());

function createCart() {
  const items = ['trà'];
  return { getItems: () => items };
}
const cart = createCart();
cart.getItems().push('added from outside');
console.log('leaked array:', cart.getItems());
```

Kết quả của `misconceptions.js`:

```
var: [ 3, 3, 3 ]
let: [ 0, 1, 2 ]
shared state: 3
leaked array: [ 'trà', 'added from outside' ]
```

1. **Tạo hàm trong vòng lặp `var`.** Chỉ có **một** biến `i` cho cả vòng lặp, và khi các hàm chạy thì nó đã là 3. `let` tạo biến mới cho mỗi vòng.
2. **Đặt trạng thái ra ngoài hàm tạo.** Mọi bộ đếm dùng chung `shared`. Khai báo biến **bên trong** hàm tạo.
3. **Trả ra chính mảng bên trong.** Người gọi nhận tham chiếu và sửa được dữ liệu "riêng". Trả về bản sao: `[...items]` (bài 016).

Closure cũng giữ dữ liệu trong bộ nhớ chừng nào hàm còn được dùng. Đừng để một hàm sống lâu nhớ tới một mảng khổng lồ mà nó không cần.

# Tóm tắt

- Closure là hàm kèm các biến bên ngoài mà nó còn dùng.
- Mỗi lần gọi hàm tạo sinh ra một bộ biến riêng.
- Dùng closure để giấu trạng thái và để cấu hình sẵn một hàm.
- Closure nhớ biến, không nhớ giá trị lúc tạo.

Bài tiếp theo: `022-this-binding`, một thứ **không** được nhớ theo nơi hàm sinh ra: `this`.
