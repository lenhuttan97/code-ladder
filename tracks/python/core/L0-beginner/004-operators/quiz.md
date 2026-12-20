# Quiz: Toán tử

1. Kể tên bảy toán tử số học và cho biết mỗi cái làm gì với `7` và `2`.
2. `/` khác `//` thế nào? `7 / 2` và `7 // 2` cho gì? `4 / 2` cho gì?
3. `%` cho gì? Dùng `%` và `//` để đổi 50 giờ thành bao nhiêu ngày, bao
   nhiêu giờ lẻ.
4. Nêu thứ tự ưu tiên giữa `+`, `*`, `**`, `//`. Tính `2 + 3 * 4` và
   `(2 + 3) * 4`.
5. Phân biệt `=` và `==`. Cho một câu lệnh dùng `=` và một câu lệnh dùng `==`.
6. Kể tên sáu toán tử so sánh và nói chúng trả về kiểu gì.
7. Giải thích `and`, `or`, `not` bằng bảng đúng/sai ngắn. Thứ tự ưu tiên của
   chúng là gì?
8. **Đoán output.**
   ```python
   a = 9
   b = 4
   print(a // b)
   print(a % b)
   print(a / b)
   print(a > b and b != 0)
   ```
   Màn hình in gì?
9. **Tìm lỗi.** Một bạn viết:
   ```python
   total = 100
   people = 0
   print(total / people)
   ```
   Python báo lỗi gì? Vì sao? Nên kiểm tra gì trước khi chia?
10. **Tìm lỗi.** Một bạn viết:
    ```python
    print("10" - 3)
    ```
    Python báo gì? Sửa thế nào? Nếu đổi thành `"10" + 3` thì có chạy không?
    Vì sao?
11. Viết biểu thức kiểm tra một người từ 15 đến 25 tuổi (dùng `and` và so
    sánh). Có cách viết gọn `15 <= age <= 25` không? Thử giải thích nó đúng
    hay sai.

<details>
<summary>Đáp án gợi ý</summary>

1. `7 + 2 = 9`; `7 - 2 = 5`; `7 * 2 = 14`; `7 / 2 = 3.5`; `7 // 2 = 3`;
   `7 % 2 = 1`; `7 ** 2 = 49`.
2. `/` cho kết quả thực (luôn `float`), `//` cho phần nguyên. `7 / 2 = 3.5`,
   `7 // 2 = 3`, `4 / 2 = 2.0` (vẫn là `float`). Đáp án sai thường gặp: nói
   `4 / 2` ra `2` kiểu `int`.
3. Phần dư của phép chia. 50 giờ: `50 // 24 = 2` ngày, `50 % 24 = 2` giờ.
4. `**` trước, rồi `*`, `/`, `//`, `%`, cuối cùng `+`, `-`. `2 + 3 * 4 = 14`;
   `(2 + 3) * 4 = 20`.
5. `=` gán giá trị vào biến; `==` so sánh hai giá trị và trả `True`/`False`.
   Ví dụ `age = 18` và `age == 18`. Đáp án sai thường gặp: dùng `=` trong
   câu điều kiện thay cho `==`.
6. `==`, `!=`, `<`, `>`, `<=`, `>=`; chúng trả về `bool` (`True`/`False`).
7. `and`: đúng khi cả hai đúng; `or`: đúng khi ít nhất một đúng; `not`: đảo
   giá trị. Ưu tiên `not` → `and` → `or`.
8. `9 // 4 = 2`; `9 % 4 = 1`; `9 / 4 = 2.25`; `9 > 4` là `True`, `4 != 0` là
   `True`, nên dòng cuối in `True`. Kết quả:
   ```text
   2
   1
   2.25
   True
   ```
9. `ZeroDivisionError: division by zero`. `people = 0` nên phép chia không
   xác định. Cần kiểm tra `people != 0` trước khi chia (sẽ dùng `if`).
10. `TypeError: unsupported operand type(s) for -: 'str' and 'int'`. Sửa:
    `int("10") - 3` cho `7`. `"10" + 3` cũng lỗi
    `TypeError: can only concatenate str (not "int") to str` vì `+` không nối
    chuỗi với số nguyên.
11. `age >= 15 and age <= 25`. Python có hỗ trợ viết gọn
    `15 <= age <= 25`, và nó đúng nghĩa "15 <= age và age <= 25". Nếu chưa
    chắc, dùng dạng `and` cho rõ.

</details>
