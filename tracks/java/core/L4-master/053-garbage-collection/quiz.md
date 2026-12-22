# Quiz: Garbage collection

Trả lời mà không mở lại bài.

1. GC quyết định object nào còn sống bằng cách nào?
2. Hai object trỏ lẫn nhau, không biến nào trỏ tới chúng. Có bị dọn không?
3. Vì sao dọn vùng trẻ nhanh dù ở đó có rất nhiều rác?
4. Chương trình tạo 2 GB object tạm trong heap 64 MB mà không lỗi. Giải thích.
5. "Java có GC nên không thể rò rỉ bộ nhớ." Phản bác bằng một ví dụ.
6. Dịch vụ hết bộ nhớ sau 5 ngày. Đồng nghiệp tăng `-Xmx` gấp đôi. Điều gì sẽ xảy ra?
7. Con số nào trong log GC cho thấy rò rỉ thật?
8. Vì sao không nên gọi `System.gc()` trong code?

<details><summary>Đáp án gợi ý</summary>

1. Đi từ các gốc (stack, trường static) theo mọi tham chiếu; object nào tới được thì sống.
2. Có. Không đi tới được từ gốc. Sai thường gặp: nghĩ chúng giữ nhau sống như trong cách đếm tham chiếu.
3. Chi phí phụ thuộc số object còn sống phải chuyển đi, thường rất ít.
4. Object tạm chết ngay, vùng trẻ được dọn nhiều lần và dùng lại.
5. Map `static` chỉ thêm không bớt: mọi phần tử vẫn với tới được.
6. Sập muộn hơn, khoảng gấp đôi thời gian. Nguyên nhân còn nguyên.
7. Lượng bộ nhớ còn lại sau mỗi lần dọn vùng già tăng dần theo thời gian.
8. Chỉ là lời đề nghị, có thể gây dừng lâu, và JVM biết lúc nào nên dọn hơn bạn.

</details>
