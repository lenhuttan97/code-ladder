---
title: "Prototype: đi hỏi người đứng sau"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/022-this-binding
status: verified
scene3d: null
sources:
  - https://javascript.info/prototype-inheritance
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Inheritance_and_the_prototype_chain
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Mô tả JavaScript tìm một thuộc tính qua chuỗi prototype thế nào.
2. Tạo object kế thừa từ object khác bằng `Object.create`.
3. Phân biệt thuộc tính **riêng** với thuộc tính kế thừa.
4. Giải thích `new` nối đối tượng mới với `Fn.prototype` ra sao.

# Giải thích

Bạn đã gọi `[1, 2].map(...)` từ bài 013. Nhưng mảng `[1, 2]` chỉ có hai phần tử; nó lấy `map` ở đâu ra?

## Chuỗi prototype

Mỗi object có một liên kết ẩn tới một object khác, gọi là **prototype** của nó. Khi đọc `obj.x`:

1. `obj` tự có `x` thì dùng luôn.
2. Không có thì hỏi prototype của `obj`.
3. Vẫn không có thì hỏi prototype của prototype, tới khi gặp `null`. Lúc đó kết quả là `undefined`.

```text
[1, 2]  ──>  Array.prototype  ──>  Object.prototype  ──>  null
             map, filter, ...      toString, ...
```

Giống như hỏi đường: người này không biết thì chỉ sang người kế tiếp.

**Đọc** thì đi theo chuỗi. **Ghi** thì khác: gán `obj.x = 1` tạo thuộc tính ngay trên `obj`, không động tới prototype.

`this` vẫn theo quy tắc ở bài 022: `cat.describe()` thì `this` là `cat`, dù `describe` tìm thấy ở nơi khác.

# Ví dụ

## Ví dụ mẫu (I Do)

### Nối hai object

```javascript
const animal = {
  legs: 4,
  describe() {
    return `${this.name} có ${this.legs} chân`;
  },
};

const cat = Object.create(animal);
cat.name = 'Mèo';

const bird = Object.create(animal);
bird.name = 'Chim';
bird.legs = 2;

console.log(cat.describe());
console.log(bird.describe());
console.log('own keys of cat:', Object.keys(cat));
console.log('legs is inherited:', 'legs' in cat, Object.hasOwn(cat, 'legs'));
console.log('animal unchanged:', animal.legs);
```

Kết quả của `demo.js`:

```
Mèo có 4 chân
Chim có 2 chân
own keys of cat: [ 'name' ]
legs is inherited: true false
animal unchanged: 4
```

- `cat` không có `legs` nên lấy của `animal`. `bird` có `legs` riêng, và nó che giá trị ở prototype.
- Gán `bird.legs = 2` không làm `animal` thay đổi.
- `in` tính cả thuộc tính kế thừa; `Object.hasOwn` chỉ tính thuộc tính riêng.

### Các kiểu có sẵn cũng vậy

```javascript
const numbers = [1, 2];

console.log(Object.getPrototypeOf(numbers) === Array.prototype);
console.log(Object.getPrototypeOf(Array.prototype) === Object.prototype);
console.log(Object.getPrototypeOf(Object.prototype));
console.log(Object.hasOwn(numbers, 'map'), Object.hasOwn(Array.prototype, 'map'));
```

Kết quả của `built_in.js`:

```
true
true
null
false true
```

Mọi mảng dùng chung **một** hàm `map`, nằm ở `Array.prototype`.

### `new` làm gì?

Trước khi có `class`, người ta tạo kiểu mới bằng hàm khởi tạo:

```javascript
function Product(name, price) {
  this.name = name;
  this.price = price;
}

Product.prototype.label = function () {
  return `${this.name}: ${this.price}`;
};

const tea = new Product('Trà', 30000);
const cake = new Product('Bánh', 45000);

console.log(tea.label(), '|', cake.label());
console.log('one shared function:', tea.label === cake.label);
console.log('prototype:', Object.getPrototypeOf(tea) === Product.prototype, tea instanceof Product);
```

Kết quả của `constructor.js`:

```
Trà: 30000 | Bánh: 45000
one shared function: true
prototype: true true
```

`new Product('Trà', 30000)` làm bốn việc: tạo object rỗng; nối prototype của nó với `Product.prototype`; chạy hàm với `this` là object đó; trả object về. Phương thức đặt ở `Product.prototype` nên một triệu sản phẩm vẫn chỉ cần một hàm.

Tên gọi dễ nhầm: `Product.prototype` là object mà **các sản phẩm** sẽ nối tới. Nó không phải là prototype của chính hàm `Product`.

## Cùng làm (We Do): cấu hình mặc định

```js
const defaults = { color: 'xanh', size: 'M' };
const order = ____(defaults);
order.size = 'L';

console.log(order.color, order.size); // ____ ____
delete order.size;
console.log(order.size);              // ____
```

Gợi ý: `delete` xóa thuộc tính riêng. Sau đó, việc tìm `size` đi tiếp tới đâu?

Đáp án (`we_do.js`):

```javascript
const defaults = { color: 'xanh', size: 'M' };
const order = Object.create(defaults);
order.size = 'L';

console.log(order.color, order.size);
delete order.size;
console.log(order.size);
```

```
xanh L
M
```

## Tự làm (You Do)

Lời giải nằm trong `code/`.

1. `you_do_1.js`: object `vehicle` có phương thức `move()`. Tạo `bike` kế thừa từ nó, có `name` và `speed` riêng.
2. `you_do_2.js`: `chainLength(value)` đếm số prototype phía sau một object. Đoán kết quả cho `{}`, `[]` và `Object.create(null)`.
3. `you_do_3.js`: dùng hàm khởi tạo, cho `Dog` kế thừa `Animal`, và `speak` của `Dog` gọi lại `speak` của `Animal`. Bài này cố tình dài dòng; bài 024 sẽ viết lại bằng vài dòng.

Kết quả của bài 2:

```
1 2 0
```

`Object.create(null)` không có prototype, nên không có cả `toString`. Nó hợp để làm bảng tra với khóa bất kỳ, dù `Map` (bài 034) thường tốt hơn.

# Lỗi hay gặp

```javascript
const base = { tags: [] };
const first = Object.create(base);
const second = Object.create(base);
first.tags.push('sale');
console.log('shared array:', second.tags);

const settings = Object.create({ inherited: 1 });
settings.own = 2;
const seen = [];
for (const key in settings) {
  seen.push(key);
}
console.log('for...in:', seen, '| Object.keys:', Object.keys(settings));

function User(name) {
  this.name = name;
}
User.prototype.hello = () => typeof this.name;
console.log('arrow on a prototype:', new User('Lan').hello());

const scores = { lan: 9 };
console.log('in finds inherited names:', 'toString' in scores, Object.hasOwn(scores, 'toString'));
```

Kết quả của `misconceptions.js`:

```
shared array: [ 'sale' ]
for...in: [ 'own', 'inherited' ] | Object.keys: [ 'own' ]
arrow on a prototype: undefined
in finds inherited names: true false
```

1. **Đặt mảng hoặc object ở prototype.** `first.tags.push(...)` chỉ **đọc** `tags` rồi sửa mảng chung, nên `second` cũng bị ảnh hưởng. Dữ liệu riêng phải tạo trong hàm khởi tạo.
2. **`for...in` đi qua cả thuộc tính kế thừa.** Dùng `Object.keys` hoặc `Object.entries`.
3. **Dùng hàm mũi tên trên prototype.** `this` không phải là đối tượng (bài 022).
4. **Kiểm tra khóa bằng `in`.** `'toString' in scores` là `true` dù không ai thêm nó. Dùng `Object.hasOwn`.

Đừng thêm phương thức vào `Array.prototype` hay `Object.prototype`: mọi thư viện trong chương trình đều bị ảnh hưởng.

# Tóm tắt

- Đọc thuộc tính thì đi dọc chuỗi prototype; ghi thì ghi vào chính object.
- `Object.create(proto)` tạo object nối tới `proto`.
- `new Fn()` nối đối tượng mới tới `Fn.prototype`; phương thức đặt ở đó để dùng chung.
- `Object.hasOwn` cho biết thuộc tính có phải của riêng object không.

Bài tiếp theo: `024-classes`, cú pháp gọn cho đúng cơ chế này.
