# Quiz: Chương trình đầu tiên

1. Chương trình Java bắt đầu từ đâu? Hàm nào được JVM gọi đầu tiên khi chạy?
2. File `.java` chứa gì? File `.class` chứa gì? Hai file này khác nhau như thế nào?
3. Dùng `javac` và `java` như thế nào để dịch và chạy `Hello.java`? Lệnh nào nhận tên file, lệnh nào nhận tên lớp?
4. `System.out.println` và `System.out.print` khác nhau ở đâu?
5. Từ Java 11, lệnh gì chạy thẳng mã nguồn mà không cần tạo file `.class`?
6. Dự đoán output:
   ```java
   System.out.print("A");
   System.out.println("B");
   System.out.print("C");
   ```
7. Tìm lỗi:
   ```java
   class App {
       void main(String[] args) {
           System.out.println("Oi");
       }
   }
   ```
   Chạy trên JDK 21, thông báo lỗi là gì, sửa như thế nào? Trên JDK 25 thì sao?
8. Bạn gõ `java Hello.class` mà bị lỗi. Thông báo lỗi là gì, và lệnh đúng là gì?
9. Bạn chạy `java Hello` chưa có `Hello.class`. Thông báo lỗi là gì?

<details>
<summary>Đáp án gợi ý</summary>

1. Bắt đầu từ một lớp (`class`) chứa hàm `main`; JVM gọi `public static void main(String[] args)` đầu tiên.
2. `.java` chứa mã nguồn (bạn viết); `.class` chứa bytecode (kết quả `javac`, chạy được bởi JVM).
3. `javac Hello.java` dịch; `java Hello` chạy (tên lớp, không có `.class` hay `.java`).
4. `println` in rồi xuống dòng; `print` in không xuống dòng.
5. `java Hello.java` (chế độ nguồn, JDK 11+).
6. Hai dòng: `AB` (dòng 1) và `C` (dòng 2, chưa xuống dòng).
7. Thiếu `public static` ở hàm main. Lỗi: `Main method not found in class App`. Sửa: `public static void main(String[] args)`. Trên JDK 25 trở lên, đoạn này chạy được vì Java 25 chấp nhận `main` không có `public static` (JEP 512).
8. `Error: Could not find or load main class Hello.class`. `java` nhận tên lớp, không tên file. Đúng: `javac Hello.java` rồi `java Hello`.
9. `Error: Could not find or load main class Hello`. Cần `javac Hello.java` để tạo `Hello.class` trước.

</details>
