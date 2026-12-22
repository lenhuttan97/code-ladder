# Quiz: Chiến lược kiểm thử

Trả lời mà không mở lại bài.

1. Unit, integration, contract: mỗi loại bắt được lỗi gì mà hai loại kia dễ bỏ sót?
2. Mọi unit test xanh nhưng hai dịch vụ không nói chuyện được với nhau. Vì sao có thể xảy ra?
3. Contract test chạy cùng bộ câu hỏi cho những gì? Mục đích?
4. Bản giả trả `null` cho sản phẩm lạ, bản thật trả 0. Hậu quả là gì?
5. Xếp mức test cho: làm tròn tiền, câu SQL có `JOIN`, luồng thanh toán từ đầu tới cuối.
6. Vì sao test trên H2 không đủ khi production dùng PostgreSQL?
7. Dự án đạt 95% coverage mà vẫn nhiều lỗi. Giải thích.
8. `verify(mock).save(order)` có vấn đề gì? Thay bằng gì?

<details><summary>Đáp án gợi ý</summary>

1. Unit: quy tắc nghiệp vụ và trường hợp lẻ. Integration: SQL, cấu hình, định dạng thật. Contract: hai bên hiểu khác nhau, bản giả khác bản thật.
2. Unit test dùng bản giả, và bản giả không giống dịch vụ thật.
3. Cho bản giả và bản thật, để biết bản giả đáng tin.
4. Lập trình viên xử lý một tình huống không có thật và bỏ sót tình huống có thật.
5. Unit; integration với cơ sở dữ liệu thật; một test đi hết hệ thống.
6. Cú pháp, kiểu dữ liệu, khóa và kế hoạch truy vấn khác nhau.
7. Coverage chỉ nói dòng đã chạy, không nói kết quả có được kiểm tra hay không.
8. Nó kiểm tra cách cài đặt thay vì kết quả. Dùng bản giả có trạng thái rồi kiểm tra trạng thái sau cùng.

</details>
