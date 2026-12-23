# Quiz: profile và thuộc tính

Trả lời mà không mở lại bài.

1. `@Profile("!test")` nghĩa là gì?
2. Hai cách bật profile.
3. Không bật profile nào thì profile nào có hiệu lực?
4. File ghi `port=80`, chạy với `-Dport=90`. `env.getProperty("port")`?
5. `getProperty` và `getRequiredProperty` khác gì?
6. `setActiveProfiles` gọi sau khi context đã chạy. Kết quả?
7. Một bean biến mất trên máy thật. Kiểm gì đầu tiên?
8. Mật khẩu database nên đặt ở đâu?

<details><summary>Đáp án gợi ý</summary>

1. Bean tồn tại khi `test` không bật.
2. `-Dspring.profiles.active=...`, `setActiveProfiles` trước `refresh`.
3. `default`.
4. `90`.
5. Cái sau ném lỗi khi thiếu.
6. Không có tác dụng lên bean đã tạo. Sai thường gặp: nghĩ bean được tạo lại.
7. Profile đang bật.
8. Biến môi trường hoặc kho bí mật, không nằm trong repo.

</details>
