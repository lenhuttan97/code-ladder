---
title: "Class: khuôn tạo đối tượng"
track: nodejs/javascript
level: L2
prereqs:
  - tracks/nodejs/javascript/L2-mid/023-prototypes
status: verified
scene3d: null
sources:
  - https://javascript.info/classes
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/Private_elements
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết class có `constructor`, phương thức, getter và setter.
2. Bảo vệ dữ liệu bằng trường private `#name`.
3. Kế thừa bằng `extends`, và gọi lớp cha bằng `super`.
4. Quyết định khi nào dùng `static`, và khi nào object thường là đủ.

# Giải thích

Bài 023 tạo kiểu mới bằng hàm khởi tạo và `prototype`, khá dài dòng. `class` làm **cùng một việc** với cú pháp gọn hơn: phương thức viết trong class vẫn nằm ở `prototype`, và `new` vẫn làm bốn việc cũ.

Các phần của một class:

| Viết | Ý nghĩa |
|---|---|
| `constructor(...)` | chạy khi `new`, gán dữ liệu ban đầu |
| `method() {}` | phương thức dùng chung |
| `#price` | trường private, chỉ code trong class chạm được |
| `get price()`, `set price(v)` | đọc và gán như thuộc tính, nhưng chạy code của bạn |
| `static method()` | thuộc về class, không thuộc về từng đối tượng |

`#` không phải là quy ước đặt tên: truy cập `#price` từ ngoài class là **lỗi cú pháp**, file không chạy được.

# Ví dụ

## Ví dụ mẫu (I Do)

### Sản phẩm không thể có giá sai

```javascript
class Product {
  #price;

  constructor(name, price) {
    this.name = name;
    this.price = price;
  }

  get price() {
    return this.#price;
  }

  set price(value) {
    if (!(value > 0)) {
      throw new RangeError(`price must be positive, got ${value}`);
    }
    this.#price = value;
  }

  label() {
    return `${this.name}: ${this.#price}`;
  }

  static compareByPrice(a, b) {
    return a.price - b.price;
  }
}

const tea = new Product('Trà', 30000);
const cake = new Product('Bánh', 25000);

console.log(tea.label());
console.log([tea, cake].sort(Product.compareByPrice).map((product) => product.name));

try {
  tea.price = -1;
} catch (error) {
  console.log(`${error.name}: ${error.message}`);
}
console.log('still', tea.price, '| visible keys:', Object.keys(tea));
```

Kết quả của `demo.js`:

```
Trà: 30000
[ 'Bánh', 'Trà' ]
RangeError: price must be positive, got -1
still 30000 | visible keys: [ 'name' ]
```

Lý do của từng quyết định:

- `constructor` gán `this.price = price`, tức đi qua **setter**. Nhờ vậy quy tắc "giá phải dương" chỉ viết một lần, và áp dụng cả lúc tạo lẫn lúc sửa.
- `!(value > 0)` bắt được cả `NaN` và chuỗi không phải số, còn `value <= 0` thì bỏ sót `NaN`.
- `compareByPrice` là `static` vì nó so hai sản phẩm, không thuộc về riêng sản phẩm nào.
- `#price` không xuất hiện trong `Object.keys`.

### Kế thừa

```javascript
class Shape {
  constructor(name) {
    this.name = name;
  }

  area() {
    throw new Error(`${this.constructor.name} must implement area()`);
  }

  describe() {
    return `${this.name}: ${this.area()}`;
  }
}

class Rectangle extends Shape {
  constructor(width, height) {
    super('Chữ nhật');
    this.width = width;
    this.height = height;
  }

  area() {
    return this.width * this.height;
  }
}

class Square extends Rectangle {
  constructor(side) {
    super(side, side);
    this.name = 'Vuông';
  }

  describe() {
    return `${super.describe()} (cạnh ${this.width})`;
  }
}

for (const shape of [new Rectangle(2, 3), new Square(4)]) {
  console.log(shape.describe());
}
console.log(typeof Square, Object.getPrototypeOf(Square.prototype) === Rectangle.prototype);
```

Kết quả của `inheritance.js`:

```
Chữ nhật: 6
Vuông: 16 (cạnh 4)
function true
```

- `describe` viết ở `Shape` nhưng gọi `this.area()` của đúng lớp con. Đó là **đa hình**.
- Lớp con có `constructor` thì phải gọi `super(...)` **trước khi** dùng `this`.
- `super.describe()` gọi bản của lớp cha rồi thêm phần của mình.

Kế thừa chỉ hợp khi nói được "A **là một** B". Nếu chỉ muốn dùng lại vài hàm, hãy cho đối tượng này **chứa** đối tượng kia, hoặc viết hàm thường.

## Cùng làm (We Do): bộ đếm

Viết lại bộ đếm của bài 021 bằng class, gọi nối tiếp được:

```js
class Counter {
  ____ = 0;

  increase() {
    this.#count += 1;
    return ____;
  }

  ____ value() {
    return this.#count;
  }
}

const counter = new Counter();
counter.increase().increase();
console.log(counter.value);
```

Gợi ý: `counter.increase()` phải trả về thứ có phương thức `increase`. `counter.value` không có ngoặc tròn.

Đáp án (`we_do.js`):

```javascript
class Counter {
  #count = 0;

  increase() {
    this.#count += 1;
    return this;
  }

  get value() {
    return this.#count;
  }
}

const counter = new Counter();
counter.increase().increase();
console.log(counter.value);
```

```
2
```

## Tự làm (You Do)

Lời giải nằm trong `code/`.

1. `you_do_1.js`: `Temperature` lưu độ C, có getter `fahrenheit`, và `static fromFahrenheit(value)` tạo đối tượng từ độ F.
2. `you_do_2.js`: `Stack` có `push`, `pop`, `size`, và không ai lấy được mảng bên trong.
3. `you_do_3.js`: viết lại `Animal` và `Dog` của bài 023 bằng `class`. So số dòng.

Lời giải bài 1:

```javascript
class Temperature {
  constructor(celsius) {
    this.celsius = celsius;
  }

  get fahrenheit() {
    return this.celsius * 1.8 + 32;
  }

  static fromFahrenheit(value) {
    return new Temperature((value - 32) / 1.8);
  }
}

console.log(new Temperature(100).fahrenheit, Temperature.fromFahrenheit(212).celsius);
```

```
212 100
```

`fromFahrenheit` là một **hàm tạo có tên**: nó nói rõ con số truyền vào có ý nghĩa gì, điều mà `new Temperature(212)` không cho biết.

# Lỗi hay gặp

```javascript
class Animal {
  constructor(name) {
    this.name = name;
  }

  hello() {
    return `Tôi là ${this.name}`;
  }
}

class NoSuper extends Animal {
  constructor(name) {
    this.name = name;
  }
}

function attempt(label, action) {
  try {
    console.log(`${label}:`, action());
  } catch (error) {
    console.log(`${label}: ${error.name}: ${error.message}`);
  }
}

attempt('no super()', () => new NoSuper('Rex'));
attempt('no new', () => Animal('Rex'));
attempt('method taken out', () => {
  const { hello } = new Animal('Rex');
  return hello();
});
attempt('static on an instance', () => {
  class Tools {
    static build() {
      return 'ok';
    }
  }
  return new Tools().build();
});
```

Kết quả của `misconceptions.js`:

```
no super(): ReferenceError: Must call super constructor in derived class before accessing 'this' or returning from derived constructor
no new: TypeError: Class constructor Animal cannot be invoked without 'new'
method taken out: TypeError: Cannot read properties of undefined (reading 'name')
static on an instance: TypeError: (intermediate value).build is not a function
```

1. **Quên `super()`** trong constructor của lớp con.
2. **Quên `new`.** Khác với hàm khởi tạo kiểu cũ, class báo lỗi ngay.
3. **Lấy phương thức ra khỏi đối tượng.** `this` bị mất như ở bài 022. Dùng hàm mũi tên khi truyền làm callback.
4. **Gọi phương thức `static` trên đối tượng.** Phải gọi qua tên class: `Tools.build()`.
5. **Dùng class cho mọi thứ.** Dữ liệu đơn giản thì `{ name, price }` là đủ. Class có ích khi có **quy tắc** phải giữ, hoặc nhiều đối tượng có chung hành vi.

# Tóm tắt

- `class` là cú pháp gọn của hàm khởi tạo và prototype.
- `#field` giấu dữ liệu; getter và setter kiểm soát việc đọc và ghi.
- `extends` để kế thừa; gọi `super(...)` trước khi dùng `this`.
- `static` cho việc không thuộc về riêng một đối tượng.

Bài tiếp theo: `025-project-bank-account`, dùng tất cả để mô hình hóa tài khoản ngân hàng.
