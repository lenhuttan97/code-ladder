# Quiz: Phương thức

1. Đọc `static double area(double width, double height)`: kiểu trả về, tên, tham số là gì?
2. `void` nghĩa là gì? Khi nào nên trả về giá trị thay vì in?
3. Hai phương thức chỉ khác **kiểu trả về** có nạp chồng được không?
4. Java không có giá trị mặc định cho tham số. Bạn thay thế thế nào?
5. **Đoán output.**
   ```java
   static int f(int x) {
       x = x * 2;
       return x;
   }
   // trong main:
   int x = 5;
   f(x);
   System.out.println(x);
   System.out.println(f(x));
   ```
6. **Đoán output.** `return 7 / 2;` trong phương thức khai báo `static double half()` cho giá trị nào?
7. **Tìm lỗi.** Báo `missing return statement`, vì sao?
   ```java
   static int firstEven(int[] numbers) {
       for (int n : numbers) {
           if (n % 2 == 0) {
               return n;
           }
       }
   }
   ```
8. **Tìm lỗi.** `int r = show(3);` với `static void show(int n)`. Sửa thế nào?
9. Vì sao sửa `scores[0]` trong phương thức thì chỗ gọi thấy, còn `scores = new int[3]` thì không?
10. Viết `static boolean isLeap(int year)`: chia hết cho 4 nhưng không chia hết cho 100, hoặc chia hết
    cho 400.

<details>
<summary>Đáp án gợi ý</summary>

1. `double`, `area`, hai tham số `double` tên `width` và `height`.
2. Không trả về gì. Trả về giá trị khi chỗ gọi còn cần dùng kết quả để tính tiếp.
3. Không. Danh sách tham số phải khác; chỗ gọi không cho biết cần kiểu trả về nào.
4. Nạp chồng: bản ít tham số gọi bản đủ tham số với giá trị thường dùng.
5. `5` rồi `10`. Đáp án sai thường gặp: `10` ở dòng đầu.
6. `3.0`. Chia số nguyên trước, rồi mới đổi sang `double`.
7. Mảng không có số chẵn thì hết vòng lặp mà chưa `return`. Thêm một `return` cuối, ví dụ `return -1;`,
   và ghi rõ nghĩa của nó.
8. `show` không trả về gì. Bỏ `int r =`, hoặc đổi `show` thành trả về `int`.
9. Phần tử thuộc mảng chung; còn gán lại chỉ đổi bản sao địa chỉ trong tham số.
10. `return (year % 4 == 0 && year % 100 != 0) || year % 400 == 0;`

</details>
