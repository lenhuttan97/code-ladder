# Quiz: Cài đặt JDK và IDE lần đầu

1. JDK, JRE, JVM khác nhau thế nào? Muốn viết và dịch code Java cần cái nào?
2. LTS là gì? Kể tên các bản LTS của Java bạn biết.
3. Bạn đang cài Java trên Ubuntu. Lệnh nào để cài JDK 21?
4. Sau khi cài JDK, bạn gõ hai lệnh nào để kiểm tra xem đã cài đúng chưa? Bạn mong thấy thông tin gì?
5. Bạn cài nhầm JRE (không phải JDK) rồi gõ `javac Hello.java`. Điều gì sẽ xảy ra, và bạn phải làm gì để sửa?
6. Bạn lưu chương trình vào file `hello.java`, nhưng lớp trong file tên `Hello`. Gõ `javac hello.java` sẽ ra thông báo lỗi gì? Sửa như thế nào?
7. Bạn quên dấu `;` ở cuối lệnh in. Thông báo lỗi của trình biên dịch là gì, và sửa như thế nào?
8. Học Java có cần mua IntelliJ IDEA Ultimate không? Bài này dùng IntelliJ IDEA để làm gì?

<details>
<summary>Đáp án gợi ý</summary>

1. JVM chạy bytecode; JRE = JVM + thư viện, đủ để chạy; JDK = JRE + công cụ như `javac`, đủ để viết và dịch. Viết và dịch code cần JDK.
2. Bản được hỗ trợ dài hạn: 8, 11, 17, 21, 25.
3. `sudo apt update && sudo apt install openjdk-21-jdk`
4. `java -version` và `javac -version`; mong thấy phiên bản (ví dụ `openjdk version "21.0.13.1"` và `javac 21.0.13.1`).
5. Trình báo `Command 'javac' not found` (JRE không có `javac`). Sửa: cài JDK.
6. `error: class Hello is public, should be declared in a file named Hello.java`. Sửa: đổi tên file thành `Hello.java`.
7. `error: ';' expected`. Sửa: thêm `;` vào cuối lệnh.
8. Không. Từ bản 2025.3 chỉ còn một bộ cài, phần lõi miễn phí là đủ. Dùng để tạo project Java, viết code và bấm nút chạy (IntelliJ tự dịch và chạy).

</details>
