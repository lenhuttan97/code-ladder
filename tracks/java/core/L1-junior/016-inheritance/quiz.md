# Quiz: Kế thừa

1. `extends` cho lớp con những gì? Những gì **không** được kế thừa?
2. Vì sao constructor của lớp con phải gọi `super(...)` trước?
3. Phân biệt ghi đè (override) và nạp chồng (overload).
4. `@Override` giúp gì nếu bỏ đi chương trình vẫn chạy?
5. **Đoán output.**
   ```java
   class A { A() { System.out.println("A"); } }
   class B extends A { B() { System.out.println("B"); } }
   // trong main:
   new B();
   ```
6. **Đoán output.**
   ```java
   class Base { int cost() { return 10; } }
   class Extra extends Base { @Override int cost() { return super.cost() * 2; } }
   // trong main:
   System.out.println(new Extra().cost());
   ```
7. **Tìm lỗi.** Trong `cost()` của lớp con viết `return cost() * 2;` thay vì `super.cost() * 2`. Chuyện gì xảy ra?
8. Chọn kế thừa hay thành phần: (a) `Manager` và `Employee`; (b) `Car` và `Engine`; (c) `Playlist` và mảng bài hát.
9. Lớp con cần số dư nhưng `balance` là `private`. Nêu cách làm nên dùng.
10. Một lớp Java có mấy lớp cha?

<details>
<summary>Đáp án gợi ý</summary>

1. Trường và phương thức. Constructor không được kế thừa; thành viên `private` có trong đối tượng nhưng không truy cập
   thẳng được.
2. Để phần của lớp cha hợp lệ trước khi lớp con dùng tới.
3. Ghi đè: cùng tên, cùng tham số, ở lớp con. Nạp chồng: cùng tên, khác tham số.
4. Trình biên dịch báo khi bạn gõ sai tên hay sai tham số, thay vì tạo ra một phương thức mới không ai gọi.
5. `A` rồi `B`: `super()` được chèn tự động và chạy trước.
6. `20`.
7. Nó tự gọi chính nó mãi, tới khi `StackOverflowError`.
8. (a) Kế thừa: quản lý là một nhân viên. (b) Thành phần: xe có động cơ. (c) Thành phần.
9. Thêm getter ở lớp cha; giữ trường `private`.
10. Một.

</details>
