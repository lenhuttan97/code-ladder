# Quiz: Xử lý chuỗi

1. Toán tử `+` làm gì với hai chuỗi? Viết một ví dụ.
2. `substring(a, b)` lấy phần nào của chuỗi? Chỉ số bắt đầu từ mấy?
3. `"Xin chào".substring(0, 3)` kết quả là gì? `"Xin chào".substring(4)` kết quả là gì?
4. Phân biệt `==` và `equals` khi so sánh hai chuỗi. Dùng cái nào để so sánh hai chuỗi?
5. `"Nguyễn Văn An".substring(0, 6)` kết quả là gì?
6. `"Xin chào".substring(0, 100)` sẽ ra sao? Thông báo lỗi là gì?
7. `"Xin".substring(0, 1)` có thay đổi chuỗi "Xin" thành "X" không? Tại sao?
8. `System.out.printf("Tên: %s, tuổi: %d%n", "An", 15)` in ra gì?
9. Hai chuỗi literal `"Xin chào"` và `"Xin chào"` dùng `==` có in `true` không? Tại sao?
10. `new String("Xin chào") == new String("Xin chào")` in ra gì?

<details>
<summary>Đáp án gợi ý</summary>

1. `+` nối hai chuỗi thành một chuỗi. Ví dụ `"Xin " + "chào" = "Xin chào"`.
2. Lấy phần từ chỉ số `a` đến trước chỉ số `b` (không bao gồm `b`). Chỉ số bắt đầu từ 0.
3. `"Xin"`, rồi `"chào"`.
4. `==` so sánh hai biến có trỏ đến cùng vùng nhớ; `equals` so sánh nội dung hai chuỗi. Dùng `equals`.
5. `"Nguyễn"`.
6. Ngoài phạm vi → `java.lang.StringIndexOutOfBoundsException`.
7. Không. `String` không thể thay đổi (immutable); `substring` trả về chuỗi mới, chuỗi gốc giữ nguyên.
8. `Tên: An, tuổi: 15` (và xuống dòng).
9. Có, in `true` — Java dùng chung hai literal trong *string pool*.
10. `false` — `new String` tạo hai đối tượng khác nhau, nên `==` là `false`.

</details>
