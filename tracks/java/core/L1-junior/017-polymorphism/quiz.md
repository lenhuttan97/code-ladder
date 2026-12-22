# Quiz: Đa hình

1. `Vehicle v = new Truck(...)`: kiểu của biến và kiểu thật của đối tượng là gì? Mỗi kiểu quyết định điều gì?
2. Vì sao vòng lặp trên `Delivery[]` không cần biết từng loại giao hàng?
3. `println(x)` in ra `Pet@6d06d69c`. Vì sao, và sửa thế nào?
4. **Đoán output.**
   ```java
   class A { String name() { return "A"; } String hello() { return "Chào " + name(); } }
   class B extends A { @Override String name() { return "B"; } }
   // trong main:
   A x = new B();
   System.out.println(x.hello());
   ```
5. **Đoán kết quả** của từng dòng: `new Dog() instanceof Animal`, `new Animal() instanceof Dog`,
   `null instanceof Dog`.
6. **Tìm lỗi.** `Animal a = new Dog(); a.fetch();` báo `cannot find symbol` dù `Dog` có `fetch`. Giải thích.
7. **Tìm lỗi.** `Dog d = new Animal();` có biên dịch không? Vì sao?
8. `ClassCastException` xảy ra lúc biên dịch hay lúc chạy?
9. Khi nào `instanceof` là dấu hiệu nên sửa thiết kế?
10. Thêm loại nhân viên mới vào bản dùng `if` theo chuỗi và bản dùng lớp. Mỗi bản phải sửa những đâu?

<details>
<summary>Đáp án gợi ý</summary>

1. Biến: `Vehicle`, quyết định gọi được phương thức nào. Đối tượng: `Truck`, quyết định bản nào chạy.
2. Mỗi đối tượng tự chạy bản `fee` của lớp mình.
3. Đang dùng `toString()` mặc định của `Object`. Ghi đè `toString()`.
4. `Chào B`. `hello` nằm ở `A` nhưng `name()` vẫn chọn theo đối tượng thật. Đáp án sai thường gặp: `Chào A`.
5. `true`, `false`, `false`.
6. Trình biên dịch chỉ nhìn kiểu biến `Animal`, không có `fetch`.
7. Không. Không phải động vật nào cũng là chó.
8. Lúc chạy.
9. Khi có một chuỗi `instanceof` chọn cách tính cho từng loại; nên thành phương thức ghi đè.
10. Bản `if`: mọi hàm có chuỗi `if` theo loại. Bản lớp: thêm một lớp mới, vòng lặp giữ nguyên.

</details>
