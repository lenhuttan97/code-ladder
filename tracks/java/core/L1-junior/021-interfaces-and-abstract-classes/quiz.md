# Quiz: Interface và abstract class

1. Interface cam kết điều gì? Ai kiểm tra cam kết đó và lúc nào?
2. Vì sao `OrderService` nhận `Notifier` thay vì tự `new EmailNotifier()`?
3. Nêu hai điều abstract class có mà interface không có.
4. `default` method dùng để làm gì?
5. Một lớp `extends` được mấy lớp, `implements` được mấy interface?
6. **Đoán output.**
   ```java
   interface Greeter {
       String name();
       default String greet() { return "Chào " + name(); }
   }
   class Lan implements Greeter { public String name() { return "Lan"; } }
   // trong main:
   Greeter g = new Lan();
   System.out.println(g.greet());
   ```
7. Chọn: (a) các cách sắp xếp khác nhau; (b) các loại nhân viên chung tên, mã, ngày vào làm; (c) những thứ in được ra PDF.
8. **Tìm lỗi.** `cannot implement send(String)... attempting to assign weaker access privileges`. Sửa một từ.
9. **Tìm lỗi.** `Report r = new Report("x");` với `abstract class Report`. Vì sao bị cấm?
10. `List<String> a = new ArrayList<>();` có lợi gì so với `ArrayList<String> a = ...`?

<details>
<summary>Đáp án gợi ý</summary>

1. Lớp implement phải có đủ các phương thức đó. Trình biên dịch kiểm tra lúc biên dịch.
2. Để thay cách gửi (email, SMS, bản giả khi kiểm thử) mà không sửa `OrderService`.
3. Trường riêng cho từng đối tượng và constructor.
4. Bản viết sẵn dùng chung; thêm phương thức mới vào interface mà lớp cũ không hỏng.
5. Một lớp; nhiều interface.
6. `Chào Lan`.
7. (a) Interface: chỉ khác cách làm. (b) Abstract class: chung dữ liệu. (c) Interface: những thứ rất khác nhau cùng làm được một việc.
8. Thêm `public` trước phương thức.
9. Lớp còn phương thức chưa có nội dung. Tạo đối tượng của lớp con.
10. Phần code phía sau chỉ dựa vào `List`, đổi sang loại danh sách khác chỉ sửa một chỗ.

</details>
