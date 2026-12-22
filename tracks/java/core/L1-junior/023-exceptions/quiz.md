# Quiz: Ngoại lệ

1. Trả về `false` và ném ngoại lệ khác nhau thế nào khi chỗ gọi quên xử lý?
2. Phân biệt checked và unchecked, mỗi loại một ví dụ.
3. `throws` và `throw` khác nhau thế nào?
4. Chọn loại: (a) tuổi là -3; (b) gửi đơn hàng đã gửi rồi; (c) mất mạng khi tải file.
5. **Đoán output.**
   ```java
   try {
       System.out.println("1");
       Integer.parseInt("x");
       System.out.println("2");
   } catch (NumberFormatException e) {
       System.out.println("3");
   } finally {
       System.out.println("4");
   }
   System.out.println("5");
   ```
6. **Tìm lỗi.** Vì sao không biên dịch được?
   ```java
   try { f(); }
   catch (Exception e) { }
   catch (IllegalArgumentException e) { }
   ```
7. Stack trace có các dòng `at java.base/...`, `at Cart.total(Cart.java:42)`, `at Main.main(Main.java:7)`. Xem dòng nào trước?
8. **Tìm lỗi.** `catch (Exception e) {}` gây hại gì?
9. Vì sao ngoại lệ riêng nên mang dữ liệu (như số tiền thiếu) thay vì chỉ có thông báo?
10. `try (var in = Files.newInputStream(path)) { ... }` giúp gì so với tự gọi `close()`?

<details>
<summary>Đáp án gợi ý</summary>

1. `false` bị bỏ qua im lặng; ngoại lệ làm chương trình dừng nếu không ai bắt.
2. Checked: trình biên dịch bắt xử lý, `IOException`. Unchecked: không bắt buộc, `IllegalArgumentException`.
3. `throws` ở khai báo phương thức, báo rằng có thể có lỗi này; `throw` thật sự ném lỗi.
4. (a) `IllegalArgumentException`; (b) `IllegalStateException`; (c) `IOException`.
5. `1`, `3`, `4`, `5`.
6. `Exception` đã bắt hết, khối sau không bao giờ tới được. Đặt loại con trước.
7. `Cart.java:42`, dòng đầu tiên thuộc code của mình.
8. Lỗi biến mất, kết quả sai mà không ai biết; còn bắt cả lỗi lập trình.
9. Chỗ gọi dùng được ngay con số, không phải tách chuỗi.
10. Tự đóng cả khi có lỗi giữa chừng, không quên được.

</details>
