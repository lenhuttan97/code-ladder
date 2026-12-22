# Quiz: Sealed và pattern matching

Trả lời mà không mở lại bài.

1. `sealed` khác interface thường ở điểm nào? Khác `enum` ở điểm nào?
2. Viết lại bằng một dòng `if`: `if (o instanceof Order) { Order x = (Order) o; if (x.total() > 0) ... }`.
3. Vì sao `switch` trên kiểu `sealed` không cần `default`?
4. Thêm loại `Wallet` vào `Payment`. Chuyện gì xảy ra với các `switch` đang có, khi có và khi không có `default`?
5. Đoán kết quả của `size(500)`, hoặc nói vì sao không biên dịch:

   ```java
   case Integer n -> "số";
   case Integer n when n > 100 -> "số lớn";
   ```

6. Viết `case` lấy ra `street` từ `record Customer(String name, Address address)` và `record Address(String street)`.
7. Thư viện cho phép người dùng tự thêm loại xuất file (PDF, Excel, ...). Có nên dùng `sealed` không?
8. `switch (value)` với `value` là `null` thì sao?

<details><summary>Đáp án gợi ý</summary>

1. Chỉ các kiểu được liệt kê mới cài được. Enum là danh sách giá trị cùng dạng; ở đây mỗi kiểu có dữ liệu riêng và tạo được nhiều đối tượng.
2. `if (o instanceof Order x && x.total() > 0)`.
3. Trình biên dịch biết đủ mọi kiểu con.
4. Không có `default`: lỗi biên dịch ở từng chỗ cần sửa. Có `default`: âm thầm chạy nhánh đó.
5. Không biên dịch: dòng trên đã khớp mọi `Integer`.
6. `case Customer(String name, Address(String street)) -> ...`
7. Không: danh sách phải mở.
8. `NullPointerException`, trừ khi có `case null`.

</details>
