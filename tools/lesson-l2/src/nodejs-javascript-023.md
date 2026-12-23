title: Prototype: đi hỏi người đứng sau
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Inheritance_and_the_prototype_chain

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

@@code demo.js

Kết quả của `demo.js`:

@@out demo.js

- `cat` không có `legs` nên lấy của `animal`. `bird` có `legs` riêng, và nó che giá trị ở prototype.
- Gán `bird.legs = 2` không làm `animal` thay đổi.
- `in` tính cả thuộc tính kế thừa; `Object.hasOwn` chỉ tính thuộc tính riêng.

### Các kiểu có sẵn cũng vậy

@@code built_in.js

Kết quả của `built_in.js`:

@@out built_in.js

Mọi mảng dùng chung **một** hàm `map`, nằm ở `Array.prototype`.

### `new` làm gì?

Trước khi có `class`, người ta tạo kiểu mới bằng hàm khởi tạo:

@@code constructor.js

Kết quả của `constructor.js`:

@@out constructor.js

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

@@code we_do.js

@@out we_do.js

## Tự làm (You Do)

Lời giải nằm trong `code/`.

1. `you_do_1.js`: object `vehicle` có phương thức `move()`. Tạo `bike` kế thừa từ nó, có `name` và `speed` riêng.
2. `you_do_2.js`: `chainLength(value)` đếm số prototype phía sau một object. Đoán kết quả cho `{}`, `[]` và `Object.create(null)`.
3. `you_do_3.js`: dùng hàm khởi tạo, cho `Dog` kế thừa `Animal`, và `speak` của `Dog` gọi lại `speak` của `Animal`. Bài này cố tình dài dòng; bài 024 sẽ viết lại bằng vài dòng.

Kết quả của bài 2:

@@out you_do_2.js

`Object.create(null)` không có prototype, nên không có cả `toString`. Nó hợp để làm bảng tra với khóa bất kỳ, dù `Map` (bài 034) thường tốt hơn.

# Lỗi hay gặp

@@code misconceptions.js

Kết quả của `misconceptions.js`:

@@out misconceptions.js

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
=====QUIZ
# Quiz: Prototype

Trả lời mà không mở lại bài.

1. JavaScript làm gì khi đọc `obj.color` mà `obj` không có `color`?
2. Đoán kết quả:

   ```js
   const a = { x: 1 };
   const b = Object.create(a);
   b.x = 5;
   console.log(a.x, b.x);
   delete b.x;
   console.log(b.x);
   ```

3. `[].map` nằm ở đâu? Vì sao không nằm trong từng mảng?
4. Kể bốn việc mà `new` làm.
5. Phân biệt `Product.prototype` với `Object.getPrototypeOf(product)`.
6. Mọi giỏ hàng tạo ra đều có chung danh sách món. Tìm nguyên nhân:

   ```js
   function Cart() {}
   Cart.prototype.items = [];
   ```

7. `'name' in user` và `Object.hasOwn(user, 'name')` khác nhau khi nào?
8. Vì sao không nên viết `Array.prototype.last = function () { ... }`?

<details><summary>Đáp án gợi ý</summary>

1. Hỏi prototype của `obj`, rồi prototype kế tiếp, tới `null` thì trả về `undefined`.
2. `1 5`, rồi `1`.
3. Ở `Array.prototype`, để mọi mảng dùng chung một hàm.
4. Tạo object; nối prototype; chạy hàm với `this` là object đó; trả về object.
5. Với `product = new Product()`, chúng là cùng một object. Tên đầu là nơi hàm khởi tạo khai báo phương thức.
6. Một mảng duy nhất nằm trên prototype. Viết `this.items = []` trong hàm khởi tạo.
7. Khi `name` được kế thừa: `in` là `true`, `hasOwn` là `false`.
8. Nó đổi mọi mảng trong chương trình, có thể đụng thư viện khác hoặc tính năng tương lai của ngôn ngữ.

</details>
