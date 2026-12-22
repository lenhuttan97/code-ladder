---
title: "this: ai đang gọi hàm này?"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/021-closures
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/bind
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đoán đúng giá trị của `this` bằng cách nhìn **chỗ gọi** hàm.
2. Đặt `this` theo ý muốn bằng `call`, `apply`, `bind`.
3. Dùng hàm mũi tên để giữ `this` của hàm bao ngoài.
4. Sửa lỗi mất `this` khi truyền phương thức làm callback.

# Giải thích

Bài 021: hàm nhớ **biến** theo nơi nó được viết ra. `this` thì ngược lại: với hàm thường, `this` được quyết định **mỗi lần gọi**, tùy vào cách gọi.

`this` giống chữ "tôi" trong một tờ giấy giới thiệu. Ai cầm giấy lên đọc thì "tôi" là người đó, không phải người viết ra tờ giấy.

## Bốn cách gọi

Nhìn vào chỗ gọi và hỏi lần lượt:

| Cách gọi | `this` là |
|---|---|
| `obj.method()` | `obj`, thứ đứng trước dấu chấm |
| `fn.call(x)`, `fn.apply(x)`, hàm từ `fn.bind(x)` | `x` |
| `new Fn()` | đối tượng mới (bài 024) |
| `fn()` | `undefined` trong strict mode; ngược lại là đối tượng toàn cục |

Module và thân `class` luôn ở **strict mode**. File thường thì thêm `'use strict'` ở dòng đầu.

## Hàm mũi tên không có `this` riêng

Trong hàm mũi tên, `this` được tìm như một biến thường: lấy từ hàm bao ngoài. Cách gọi không thay đổi được nó.

# Ví dụ

## Ví dụ mẫu (I Do)

### Cùng một hàm, hai người gọi

```javascript
const lan = {
  name: 'Lan',
  greet() {
    return `Tôi là ${this.name}`;
  },
};
const minh = { name: 'Minh', greet: lan.greet };

console.log(lan.greet());
console.log(minh.greet());
```

Kết quả của `demo.js`:

```
Tôi là Lan
Tôi là Minh
```

`minh.greet` và `lan.greet` là **cùng một hàm**. Thứ đứng trước dấu chấm quyết định `this`.

### Tự chọn `this`

```javascript
function introduce(greeting, mark) {
  return `${greeting}, tôi là ${this.name}${mark}`;
}
const lan = { name: 'Lan' };

console.log(introduce.call(lan, 'Chào', '!'));
console.log(introduce.apply(lan, ['Chào', '?']));

const lanIntroduces = introduce.bind(lan, 'Xin chào');
console.log(lanIntroduces('.'));
console.log('bind cannot be undone:', lanIntroduces.call({ name: 'Minh' }, '.'));
```

Kết quả của `call_apply_bind.js`:

```
Chào, tôi là Lan!
Chào, tôi là Lan?
Xin chào, tôi là Lan.
bind cannot be undone: Xin chào, tôi là Lan.
```

- `call` gọi ngay, tham số viết lần lượt. `apply` gọi ngay, tham số nằm trong một mảng.
- `bind` **không** gọi; nó trả về hàm mới đã gắn sẵn `this`, và có thể gắn luôn vài tham số đầu.

### Mũi tên bên trong phương thức

```javascript
const team = {
  name: 'Đội A',
  members: ['Lan', 'Minh'],
  list() {
    return this.members.map((member) => `${member} (${this.name})`);
  },
};

console.log(team.list());
```

Kết quả của `arrow.js`:

```
[ 'Lan (Đội A)', 'Minh (Đội A)' ]
```

Hàm truyền cho `map` là hàm mũi tên, nên `this` của nó là `this` của `list`, tức `team`.

## Cùng làm (We Do): cộng vào giỏ hàng

Dòng này báo `Cannot read properties of undefined`:

```js
[100, 200].forEach(cart.add);
```

1. `forEach` gọi hàm nhận được theo cách nào trong bảng: `obj.method()` hay `fn()`?
2. Sửa bằng hàm mũi tên: `[100, 200].forEach((price) => ____);`
3. Sửa bằng `bind`: `[100, 200].forEach(cart.add.bind(____));`

Gợi ý: `cart.add` không có ngoặc tròn chỉ **lấy** hàm ra. Dấu chấm lúc đó không còn tác dụng.

Đáp án (`we_do.js`):

```javascript
'use strict';

const cart = {
  total: 0,
  add(price) {
    this.total += price;
  },
};

[100, 200].forEach((price) => cart.add(price));
console.log(cart.total);

[300, 400].forEach(cart.add.bind(cart));
console.log(cart.total);
```

```
300
1000
```

Cách dùng hàm mũi tên thường dễ đọc hơn, vì nhìn thấy rõ `cart.add(price)`.

## Tự làm (You Do)

Lời giải nằm trong `code/`.

1. `you_do_1.js`: đoán ba kết quả trước khi chạy:

   ```js
   const player = { score: 10, read() { return this.score; } };
   const other = { score: 99, read: player.read };
   console.log(player.read(), other.read(), player.read.call({ score: 7 }));
   ```

2. `you_do_2.js`: `stopwatch.start(run)` truyền một callback cho `run`, và callback phải tăng `stopwatch.ticks`. Viết callback bằng loại hàm nào?
3. `you_do_3.js`: tự viết `myBind(fn, thisValue, ...first)` bằng closure và `apply`.

Lời giải bài 3:

```javascript
function myBind(fn, thisValue, ...first) {
  return (...rest) => fn.apply(thisValue, [...first, ...rest]);
}

function price(currency, amount) {
  return `${amount * this.rate} ${currency}`;
}

const inDong = myBind(price, { rate: 25000 }, 'VND');
console.log(inDong(2));
```

```
50000 VND
```

# Lỗi hay gặp

```javascript
'use strict';

const user = {
  name: 'Lan',
  greet() {
    return `Tôi là ${this.name}`;
  },
  arrowGreet: () => `Tôi là ${this.name}`,
  greetAll(names) {
    return names.map(function (other) {
      return `${this.name} chào ${other}`;
    });
  },
};

function attempt(label, action) {
  try {
    console.log(`${label}:`, action());
  } catch (error) {
    console.log(`${label}: ${error.name}: ${error.message}`);
  }
}

const { greet } = user;
attempt('method taken out', () => greet());
attempt('function inside map', () => user.greetAll(['Minh']));
attempt('arrow as a method', () => user.arrowGreet());
attempt('arrow with call', () => user.arrowGreet.call(user));
attempt('bind called immediately', () => typeof user.greet.bind(user));
```

Kết quả của `misconceptions.js`:

```
method taken out: TypeError: Cannot read properties of undefined (reading 'name')
function inside map: TypeError: Cannot read properties of undefined (reading 'name')
arrow as a method: Tôi là undefined
arrow with call: Tôi là undefined
bind called immediately: function
```

1. **Lấy phương thức ra khỏi object.** `const { greet } = user` rồi `greet()` là cách gọi `fn()`, nên `this` là `undefined`.
2. **Dùng `function` làm callback bên trong phương thức.** `map` gọi nó kiểu `fn()`. Đổi thành hàm mũi tên.
3. **Dùng hàm mũi tên làm phương thức.** `this` là của cả file (trong file thường là một object rỗng), không phải `user`; `call(user)` cũng không đổi được. Viết `greet() { ... }`.
4. **Tưởng `bind` là gọi.** Nó trả về một hàm. Muốn gọi ngay thì dùng `call`.

# Tóm tắt

- Hàm thường: `this` phụ thuộc cách gọi. Nhìn thứ đứng trước dấu chấm.
- `call`, `apply` gọi ngay với `this` cho trước; `bind` trả về hàm đã gắn `this`.
- Hàm mũi tên lấy `this` từ hàm bao ngoài.
- Phương thức viết bằng `method() {}`; callback bên trong viết bằng hàm mũi tên.

Bài tiếp theo: `023-prototypes`, vì sao object gọi được cả những phương thức nó không tự có.
