# Quiz: Dạy lại một ý khó của Java

Trả lời mà không mở lại bài.

1. Kể năm bước của khung bài giảng.
2. `Integer a = 1000, b = 1000;` thì `a == b` cho gì? Giải thích cho người mới bằng hai câu.
3. Vì sao phải giải thích cả trường hợp `100 == 100`?
4. `new String("tea") == "tea"` cho gì? Câu này kiểm tra điều gì ở người nghe?
5. `BigDecimal price = ...; price.add(tax);` rồi in `price`. Kết quả? Cùng cơ chế với ví dụ nào?
6. Vì sao "dưới 128 thì dùng `==` được" là câu dạy tệ?
7. Đổi câu kiểm tra "Bạn hiểu `==` chưa?" thành một câu tốt hơn.
8. Người nghe thử `"tea" == "tea"` và thấy `true`. Bạn trả lời thế nào?

<details><summary>Đáp án gợi ý</summary>

1. Đoán, chạy, cơ chế, cách viết đúng, code khác cùng cơ chế.
2. `false`. `==` hỏi có phải cùng một object không; đây là hai hộp khác nhau cùng chứa 1000.
3. Người nghe đã thấy nó ra `true`; cơ chế không giải thích được thì họ mất tin tưởng.
4. `false`. Kiểm tra họ hiểu cơ chế "cùng object" hay chỉ nhớ quy tắc cho số.
5. Giá trị cũ. Giống `String.toUpperCase()`: object bất biến, phương thức trả về object mới.
6. Nó biến một chi tiết cài đặt thành quy tắc, và code dựa vào nó sẽ hỏng khi số lớn lên.
7. Đưa một đoạn code mới, hỏi output và lý do.
8. Chuỗi viết thẳng trong code được dùng chung nên là cùng một object, giống hộp số 100. Chuỗi tạo lúc chạy thì không.

</details>
