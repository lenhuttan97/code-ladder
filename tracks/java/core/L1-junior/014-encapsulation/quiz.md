# Quiz: Đóng gói

1. `private` và `public` khác nhau thế nào? Không ghi gì thì sao?
2. Bất biến là gì? Nêu một bất biến cho lớp `Date` (ngày, tháng, năm).
3. Vì sao sinh sẵn getter và setter cho mọi trường không phải là đóng gói?
4. Thay `account.setBalance(account.getBalance() - 50)` bằng gì? Lợi gì?
5. `private final int[] scores`: phần tử có đổi được không? Biến `scores` có trỏ sang mảng khác được không?
6. **Đoán output.**
   ```java
   class Tank {
       private int liters = 5;
       void add(int n) { if (liters + n <= 10) { liters += n; } }
       int getLiters() { return liters; }
   }
   // trong main:
   Tank t = new Tank();
   t.add(4);
   t.add(4);
   System.out.println(t.getLiters());
   ```
7. **Tìm lỗi.** `error: price has private access in Product`. Cách sửa nào sai, cách nào đúng?
8. **Tìm lỗi.** Getter trả về thẳng mảng bên trong. Chuyện gì có thể xảy ra?
9. Phương thức phụ trợ chỉ dùng trong lớp nên để mức truy cập nào? Vì sao?
10. Lớp `Password` không có getter. Vì sao đó là thiết kế tốt?

<details>
<summary>Đáp án gợi ý</summary>

1. `private` chỉ trong lớp; `public` mọi nơi; không ghi thì trong cùng package.
2. Điều luôn đúng về đối tượng. Ví dụ tháng từ 1 tới 12, ngày hợp với tháng.
3. Ai cũng gán được giá trị bất kỳ, giống trường `public`; quy tắc không được giữ ở đâu cả.
4. `account.withdraw(50)`. Kiểm tra đủ tiền nằm trong lớp, chỗ gọi không quên được.
5. Phần tử đổi được; biến thì không gán lại được.
6. `9`. Lần thêm thứ hai vượt 10 nên bị bỏ qua.
7. Sai: đổi trường thành `public`. Đúng: gọi phương thức có sẵn, hoặc thêm phương thức mang nghĩa rõ ràng.
8. Bên ngoài sửa phần tử, bỏ qua mọi kiểm tra. Trả về `clone()`.
9. `private`: đổi tên hay xóa đi không ảnh hưởng ai.
10. Bên ngoài chỉ cần biết đúng hay sai; không ai đọc hoặc in lộ mật khẩu được.

</details>
