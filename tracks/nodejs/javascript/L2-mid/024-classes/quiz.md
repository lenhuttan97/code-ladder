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
