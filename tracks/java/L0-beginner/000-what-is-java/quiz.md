# Quiz: Java là gì?

1. Giải thích "Write once, run anywhere" bằng một ví dụ đời thường.
2. JVM, JRE và JDK khác nhau thế nào? Muốn viết và dịch code thì cần cái nào?
3. File `.class` chứa gì? Vì sao copy nó sang máy khác hệ điều hành vẫn chạy?
4. Java ban đầu được làm cho lĩnh vực nào? Vì sao sau đó lại hợp với Internet?
5. Kể ba trong năm mục tiêu thiết kế của Java.
6. LTS là gì? Kể tên các bản LTS của Java.
7. Vì sao một ngân hàng muốn hệ thống của mình viết bằng ngôn ngữ có kiểu chặt?
8. Nêu hai nhược điểm của Java, và một trường hợp nên chọn ngôn ngữ khác.
9. C/C++ hay gặp lỗi bộ nhớ. Java dùng những cơ chế nào để tránh?
10. Vì sao "khởi động chậm" và "tốn RAM" được gọi là cái giá có chủ đích?
11. Kể các bước JVM làm với một lớp, từ lúc đọc file `.class` tới lúc chạy.
12. Trình thông dịch và JIT khác nhau thế nào? Vì sao Java càng chạy lâu càng nhanh?
13. Lệnh `java Hello.class` sai ở đâu? Viết hai lệnh đúng để chạy chương trình.

<details>
<summary>Đáp án gợi ý</summary>

1. Dịch sách một lần sang "ngôn ngữ chung" (bytecode); mỗi nước có phiên dịch
   viên (JVM) đọc lại cho người bản xứ.
2. JVM chạy bytecode; JRE = JVM + thư viện, đủ để chạy; JDK = JRE + công cụ như
   `javac`. Viết và dịch code cần JDK.
3. Bytecode, không phải mã máy của một chip cụ thể. JVM trên mỗi máy đọc
   bytecode và chạy nó.
4. Thiết bị điện tử tiêu dùng (Green Project, 1991). Internet có đủ loại máy
   khác nhau, đúng bài toán "chạy mọi nơi".
5. Đơn giản/hướng đối tượng/quen thuộc; vững chắc và an toàn; trung lập kiến
   trúc và di động; hiệu năng cao; thông dịch, đa luồng, động.
6. Bản được hỗ trợ dài hạn: 8, 11, 17, 21, 25.
7. Lỗi sai kiểu bị bắt lúc biên dịch, trước khi chạy với tiền thật của khách.
8. Ví dụ: tốn RAM, khởi động chậm, dài dòng. Công cụ dòng lệnh cần khởi động
   tức thì: cân nhắc Go hoặc Rust.
9. Không có phép toán con trỏ; garbage collector tự giải phóng bộ nhớ; kiểm
   tra chỉ số mảng khi chạy; kiểu tĩnh bắt lỗi lúc biên dịch.
10. Chúng sinh ra từ chính cơ chế giải bài toán: JVM (để chạy mọi nơi) cần
    thời gian khởi động; GC (để không lỗi bộ nhớ) cần thêm RAM.
11. Nạp lớp (class loader) → liên kết: kiểm tra (verifier), chuẩn bị, phân
    giải → khởi tạo (khối `static`) → thực thi.
12. Thông dịch chạy từng lệnh bytecode, bắt đầu ngay nhưng chậm. JIT dịch
    đoạn code chạy nhiều thành mã máy; chạy càng lâu, càng nhiều đoạn được dịch.
13. `java` nhận tên lớp, không nhận file `.class`. Đúng: `javac Hello.java`
    rồi `java Hello`; hoặc `java Hello.java` (JDK 11+).

</details>
