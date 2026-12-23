# Quiz: cấu hình Spring Boot

Trả lời mà không mở lại bài.

1. File nào Boot tự nạp?
2. `---` và `on-profile` dùng làm gì?
3. Khóa `read-timeout` gắn vào trường nào của record?
4. File ghi `page-size: 20`, profile `prod` ghi 50, dòng lệnh ghi 5. Kết quả?
5. Cần gì để record thành bean?
6. Khóa viết sai thì chuyện gì xảy ra?
7. Muốn chặn giá trị vô lý lúc khởi động, đặt kiểm tra ở đâu?
8. Vì sao record tốt hơn nhiều `@Value` rải rác?

<details><summary>Đáp án gợi ý</summary>

1. `application.yaml` hoặc `application.properties`.
2. Tách phần cấu hình chỉ áp dụng khi profile bật.
3. `readTimeout`.
4. `5`.
5. `@EnableConfigurationProperties` (hoặc quét thuộc tính cấu hình).
6. Bị bỏ qua, trường nhận giá trị mặc định. Sai thường gặp: nghĩ sẽ báo lỗi.
7. Constructor gọn của record.
8. Một chỗ khai báo, có kiểu, kiểm được một lần.

</details>
