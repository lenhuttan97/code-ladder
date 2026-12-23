title: Class: khuôn tạo đối tượng
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes
+ https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/Private_elements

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

@@code demo.js

Kết quả của `demo.js`:

@@out demo.js

Lý do của từng quyết định:

- `constructor` gán `this.price = price`, tức đi qua **setter**. Nhờ vậy quy tắc "giá phải dương" chỉ viết một lần, và áp dụng cả lúc tạo lẫn lúc sửa.
- `!(value > 0)` bắt được cả `NaN` và chuỗi không phải số, còn `value <= 0` thì bỏ sót `NaN`.
- `compareByPrice` là `static` vì nó so hai sản phẩm, không thuộc về riêng sản phẩm nào.
- `#price` không xuất hiện trong `Object.keys`.

### Kế thừa

@@code inheritance.js

Kết quả của `inheritance.js`:

@@out inheritance.js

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

@@code we_do.js

@@out we_do.js

## Tự làm (You Do)

Lời giải nằm trong `code/`.

1. `you_do_1.js`: `Temperature` lưu độ C, có getter `fahrenheit`, và `static fromFahrenheit(value)` tạo đối tượng từ độ F.
2. `you_do_2.js`: `Stack` có `push`, `pop`, `size`, và không ai lấy được mảng bên trong.
3. `you_do_3.js`: viết lại `Animal` và `Dog` của bài 023 bằng `class`. So số dòng.

Lời giải bài 1:

@@code you_do_1.js

@@out you_do_1.js

`fromFahrenheit` là một **hàm tạo có tên**: nó nói rõ con số truyền vào có ý nghĩa gì, điều mà `new Temperature(212)` không cho biết.

# Lỗi hay gặp

@@code misconceptions.js

Kết quả của `misconceptions.js`:

@@out misconceptions.js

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
=====QUIZ
# Quiz: Class

Trả lời mà không mở lại bài.

1. Phương thức viết trong `class` nằm ở đâu: trong từng đối tượng hay ở prototype?
2. Viết class `Rectangle` có `width`, `height` và getter `area`.
3. Trường `#balance` khác gì với `_balance`?
4. Vì sao nên để `constructor` gán qua setter thay vì gán thẳng vào `#price`?
5. Tìm lỗi:

   ```js
   class Admin extends User {
     constructor(name, role) {
       this.role = role;
       super(name);
     }
   }
   ```

6. Đoán kết quả:

   ```js
   class A { hi() { return 'A'; } }
   class B extends A { hi() { return super.hi() + 'B'; } }
   console.log(new B().hi());
   ```

7. Khi nào một phương thức nên là `static`? Cho một ví dụ.
8. "Đơn hàng cần gửi email nên cho `Order extends EmailSender`." Nhận xét thiết kế này.

<details><summary>Đáp án gợi ý</summary>

1. Ở prototype, dùng chung.
2. `class Rectangle { constructor(width, height) { this.width = width; this.height = height; } get area() { return this.width * this.height; } }`
3. `#balance` bị ngôn ngữ chặn từ bên ngoài. `_balance` chỉ là lời nhắc, ai cũng đọc và sửa được.
4. Quy tắc kiểm tra chỉ viết một lần và áp dụng cả lúc tạo.
5. Dùng `this` trước `super(name)`: `ReferenceError`. Đảo hai dòng.
6. `AB`.
7. Khi không cần dữ liệu của một đối tượng cụ thể: hàm so sánh hai đối tượng, hàm tạo từ định dạng khác.
8. Đơn hàng không **là một** bộ gửi email. Truyền bộ gửi email vào cho nơi cần dùng.

</details>
