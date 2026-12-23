# Quiz: điều kiện auto-configuration

Trả lời mà không mở lại bài.

1. Muốn biết vì sao một bean không được tạo, chạy ứng dụng thế nào?
2. `@ConditionalOnClass` kiểm cái gì?
3. Bạn khai `JsonMapper` của mình. Bản mặc định ra sao?
4. Auto-configuration được tìm bằng cách nào?
5. Vì sao auto-configuration chạy sau cấu hình người dùng lại quan trọng?
6. `@ConditionalOnProperty(name="a.b", havingValue="true")`, không đặt gì. Bean có không?
7. Lỗi thiếu bean sau khi thêm điều kiện. Hai cách sửa?
8. Vì sao không nên dựa vào `@ConditionalOnMissingBean` trong `@Configuration` thường?

<details><summary>Đáp án gợi ý</summary>

1. Thêm `--debug` và đọc Negative matches.
2. Lớp có trên classpath không.
3. Không được tạo. Sai thường gặp: cả hai cùng tồn tại.
4. File `AutoConfiguration.imports`.
5. Để nó thấy bean của người dùng và lùi lại.
6. Không.
7. Đặt cùng điều kiện cho bên dùng, hoặc cung cấp mặc định.
8. Kết quả phụ thuộc thứ tự định nghĩa bean.

</details>
