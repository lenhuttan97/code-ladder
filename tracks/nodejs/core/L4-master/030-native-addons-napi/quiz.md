# Quiz: Native addon

Trả lời mà không mở lại bài.

1. Nêu hai lý do đúng và một lý do sai để viết native addon.
2. Node-API ổn định mang lại lợi ích gì cho người dùng gói?
3. Kể các bước một hàm C phải làm khi được JavaScript gọi.
4. Cùng thuật toán, C và JavaScript mất thời gian như nhau. Giải thích.
5. Một triệu lần gọi nhỏ sang C chậm hơn JavaScript. Vì sao? Thiết kế lại API thế nào?
6. Hàm C chạy 5 giây. Chuyện gì xảy ra với các yêu cầu HTTP khác?
7. Ứng dụng chạy trên máy Mac nhưng lỗi `invalid ELF header` trong container. Nguyên nhân?
8. Vì sao lỗi trong addon nguy hiểm hơn lỗi trong JavaScript?

<details><summary>Đáp án gợi ý</summary>

1. Đúng: dùng thư viện C/C++/Rust có sẵn, truy cập chức năng hệ thống. Sai: "C lúc nào cũng nhanh hơn" khi chưa đo.
2. Bản biên dịch chạy tiếp được khi nâng cấp Node.js, không phải biên dịch lại.
3. Lấy tham số, kiểm tra số lượng và kiểu, đổi sang kiểu C, tính, đổi kết quả thành giá trị JavaScript, báo lỗi nếu có.
4. V8 biên dịch vòng lặp nóng thành mã máy; phần nặng là lệnh của CPU mà cả hai đều dùng.
5. Mỗi lần qua biên giới tốn chi phí cố định. Gửi cả mảng trong một lần gọi.
6. Chờ cả 5 giây, vì hàm chạy trên thread chính. Dùng async work hoặc worker.
7. `node_modules` có file `.node` của macOS được chép vào Linux. Cài lại bên trong container.
8. Lỗi bộ nhớ làm sập cả tiến trình, không bắt được bằng `try/catch`.

</details>
