# Quiz: starters và auto-configuration

Trả lời mà không mở lại bài.

1. Starter là gì?
2. Vì sao phụ thuộc trong `pom.xml` không cần ghi version?
3. `@SpringBootApplication` gồm ba việc gì?
4. Starter web cho Spring Boot 4 tên gì?
5. Một `@Service` không được tạo mà không có lỗi. Kiểm gì trước?
6. Cách chạy ứng dụng không mở cổng nào?
7. `server.port=0` nghĩa là gì?
8. Vì sao đừng thêm starter "để sẵn"?

<details><summary>Đáp án gợi ý</summary>

1. Phụ thuộc gom sẵn bộ thư viện cho một việc.
2. Parent quản phiên bản.
3. Cấu hình, quét thành phần, bật auto-configuration.
4. `spring-boot-starter-webmvc`. Câu cũ hay gặp: `starter-web`.
5. Nó có nằm dưới package của lớp chính không, có annotation không.
6. `WebApplicationType.NONE`.
7. Chọn một cổng trống bất kỳ.
8. Kéo thêm auto-configuration và yêu cầu cấu hình không cần.

</details>
