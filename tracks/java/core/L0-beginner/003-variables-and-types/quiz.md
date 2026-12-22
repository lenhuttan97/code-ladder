# Quiz: Biến và kiểu dữ liệu

1. Biến là gì? Mỗi biến có phải có kiểu không? Vì sao?
2. Khai báo biến `int age;` rồi gán `age = 15;` là sao? Viết hai lệnh đó.
3. Phân biệt `"A"` và `'A'`, và `"123"` và `123`.
4. Có bao nhiêu kiểu nguyên thủy trong Java? Kể tên 4 kiểu.
5. `final` có nghĩa là gì? Viết một ví dụ sử dụng `final`.
6. `59 / 60` in ra gì? `59 * 100 / 60` in ra gì? Vì sao hai con số khác nhau?
7. `double y = 1 / 3;` gán giá trị nào cho `y`? Vì sao không phải `0.333…`?
8. Dự đoán output:
   ```java
   int a = 7;
   int b = 3;
   System.out.println(a + b);
   ```
9. Tìm lỗi:
   ```java
   int x = 1.1;
   ```
   Thông báo lỗi là gì, sửa như thế nào?
10. Tìm lỗi:
    ```java
    final double PI = 3.14;
    PI = 3.14159;
    ```
    Thông báo lỗi là gì, sửa như thế nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Biến là tên của một ô nhớ trong bộ nhớ; có, mỗi biến có kiểu xác định giá trị nào được lưu (ví dụ `int`, `double`).
2. `int age;` (khai báo) và `age = 15;` (gán giá trị).
3. `"A"` là chuỗi (nháy kép), `'A'` là ký tự (nháy đơn). `"123"` là chuỗi 3 ký tự, `123` là số nguyên.
4. 8 kiểu: `byte`, `short`, `int`, `long`, `float`, `double`, `char`, `boolean`.
5. `final` = biến không được phép gán lại giá trị sau khi khởi tạo (ví dụ `final double VAT = 0.1;`).
6. `0` (chia nguyên làm tròn về 0), `98` (nhân trước, chia sau, kết quả chính xác hơn).
7. `0.0` vì `1 / 3` chia nguyên kết quả `0`, rồi gán cho `double` thành `0.0`. Dùng `1.0 / 3.0`.
8. `10`.
9. `error: incompatible types: possible lossy conversion from double to int`. Sửa: `double x = 1.1;` hoặc `int x = 1;`.
10. `error: cannot assign a value to final variable PI`. Sửa: xóa dòng `PI = 3.14159;` hoặc xóa `final`.

</details>
