# Quiz: định nghĩa bean

Trả lời mà không mở lại bài.

1. `@ComponentScan` quét những package nào?
2. `@Service` khác `@Component` ở đâu?
3. Tên bean mặc định của lớp `PriceRule`? Của phương thức `@Bean Clock systemClock()`?
4. Bạn cần một bean cho lớp trong thư viện. Làm thế nào?
5. Lỗi thiếu bean dù lớp nằm trong dự án. Kể ba thứ cần kiểm.
6. Trong `@Component`, `@Bean a()` được gọi từ `@Bean b()`. Có mấy đối tượng `a`?
7. Sửa câu 6 bằng hai cách.
8. Vì sao đồng hồ nên là bean?

<details><summary>Đáp án gợi ý</summary>

1. Package của lớp mang annotation và các package con.
2. Cùng được quét; `@Service` nói rõ vai trò.
3. `priceRule`, `systemClock`.
4. Phương thức `@Bean` trong lớp `@Configuration`.
5. Annotation, vị trí package, profile.
6. Hai: một do container quản lý, một do lời gọi Java. Sai thường gặp: một.
7. Đổi sang `@Configuration`, hoặc nhận `a` qua tham số của `b`.
8. Để test đưa đồng hồ cố định vào, output lặp lại được.

</details>
