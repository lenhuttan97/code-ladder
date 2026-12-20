# Quiz: Rẽ nhánh

1. `if` kiểm tra gì? Nếu điều kiện `false` và có `else`, nhánh nào chạy?
2. Viết lệnh `if/else` in "Đủ tuổi" nếu `age >= 18`, ngược lại in "Chưa đủ tuổi".
3. `if/else if/else` chạy nhánh nào? Có thể có nhiều `else if` không?
4. `switch(day)` với `day = 3` và các case 1, 2, 3 in gì?
5. `break` ở `switch` làm gì? Nếu quên `break` sẽ ra sao?
6. `5 >= 5` kết quả là gì? `5 > 5` kết quả là gì?
7. Dự đoán output:
   ```java
   int score = 45;
   if (score >= 80) {
       System.out.println("Đạt");
   } else if (score >= 50) {
       System.out.println("Trung bình");
   } else {
       System.out.println("Chưa đạt");
   }
   ```
8. Tìm lỗi:
   ```java
   int x = 5;
   if (x = 5) {
       System.out.println("x");
   }
   ```
   Thông báo lỗi thực là gì, sửa như thế nào?

<details>
<summary>Đáp án gợi ý</summary>

1. `if` kiểm tra một điều kiện `boolean`; nếu sai và có `else`, chạy nhánh `else`.
2. `if (age >= 18) { System.out.println("Đủ tuổi"); } else { System.out.println("Chưa đủ tuổi"); }`
3. Chạy nhánh đầu tiên có điều kiện `true`; có, có thể có nhiều `else if`.
4. Case 3, in "Thứ tư".
5. `break` dừng việc chạy `switch`, tránh chạy tiếp case sau; nếu quên, Java chạy tiếp các case kế tiếp (tràn nhánh).
6. `true`, rồi `false`.
7. `45 < 50`, bỏ qua hai nhánh đầu, chạy `else`, in "Chưa đạt".
8. `error: incompatible types: int cannot be converted to boolean`. `=` gán (kết quả `int`), nhưng `if` cần `boolean`; sửa: `if (x == 5)`.

</details>
