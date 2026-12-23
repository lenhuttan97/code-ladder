# Quiz: Spring Context và IoC

Trả lời mà không mở lại bài.

1. Bean là gì?
2. "Inversion of control" đảo cái gì?
3. Một lớp có một constructor với hai tham số. Spring tìm đối số theo gì?
4. Vì sao không cần `@Autowired` trong trường hợp đó?
5. Lỗi ghi `expected at least 1 bean` nghĩa là gì, sửa ở đâu?
6. Có `EmailNotifier` và `SmsNotifier`, tham số kiểu `Notifier`. Chuyện gì xảy ra? Hai cách sửa?
7. A cần B, B cần A qua constructor. Kết quả?
8. Vì sao lớp nghiệp vụ không nên tự gọi `context.getBean`?

<details><summary>Đáp án gợi ý</summary>

1. Đối tượng do container tạo và quản lý.
2. Việc tạo và tìm phụ thuộc chuyển từ lớp của bạn sang container.
3. Theo kiểu (và tên khi cần phân biệt).
4. Chỉ có một constructor nên không có gì phải chọn.
5. Không có bean kiểu đó; đăng ký hoặc quét lớp implement.
6. Khởi động thất bại; `@Primary` hoặc `@Qualifier`. Sai thường gặp: nghĩ Spring lấy cái đăng ký trước.
7. Khởi động thất bại vì không tạo được cái nào trước.
8. Lớp sẽ phụ thuộc vào Spring và giấu mất thứ nó cần, khó test.

</details>
