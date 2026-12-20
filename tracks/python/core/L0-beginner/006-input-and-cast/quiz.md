# Quiz: Nhập dữ liệu và ép kiểu

1. `input()` trả về kiểu dữ liệu gì khi người dùng gõ `20`? Vì sao
   `input("Tuổi: ")` vẫn cần ép kiểu dù người dùng gõ toàn chữ số?
2. Lời nhắc trong `input("Tên: ")` dùng để làm gì? Nó có nằm trong giá trị
   trả về không?
3. Phân biệt `int()` và `float()`: mỗi hàm nhận dạng dữ liệu nào? Cho ví dụ
   `int("20")`, `float("20")`, `float("12.5")`, `int("12.5")`.
4. Vì sao `int("12.5")` báo lỗi? Nêu hai cách xử lý tùy theo việc bạn muốn
   giữ hay bỏ phần thập phân.
5. `ValueError` và `TypeError` khác nhau thế nào trong bài này? Cho một ví dụ
   gây mỗi lỗi.
6. Viết hai dòng code hỏi tuổi bằng `input()` rồi in `Năm sau bạn <tuổi + 1>
   tuổi.` dùng f-string.
7. **Đoán output.**
   ```python
   quantity = int(input("Số lượng: "))
   price = float(input("Đơn giá: "))
   print(f"Tổng: {quantity * price}")
   ```
   Nếu người dùng gõ `3` rồi `12.5`, chương trình in gì? Nếu dùng
   `int(input(...))` cho cả `12.5` thì sao?
8. **Tìm lỗi.** Một bạn viết:
   ```python
   age = input("Tuổi: ")
   print(age + 1)
   ```
   Khi người dùng gõ `20`, Python báo gì? Vì sao? Sửa thế nào?
9. **Tìm lỗi.** Một bạn viết:
   ```python
   price = int(input("Giá: "))
   ```
   Khi người dùng gõ `12.5`, Python báo gì? Sửa bằng cách nào nếu muốn giữ
   phần thập phân?
10. Một bạn nói: "Người dùng gõ `20` thì `input()` trả về số `20` nên cộng
    được ngay." Đúng hay sai? Giải thích và sửa lại câu cho đúng.

<details>
<summary>Đáp án gợi ý</summary>

1. `input()` luôn trả về `str` (chuỗi), kể cả khi gõ toàn chữ số: `"20"`.
   Muốn tính toán phải ép kiểu, ví dụ `int("20")`, vì `+` không nối chuỗi với
   số. Đáp án sai thường gặp: nói gõ số thì `input()` tự trả `int`.
2. Lời nhắc là chuỗi hiện ra màn hình trước khi chờ người dùng gõ (không có
   ký tự xuống dòng tự động). Nó không nằm trong giá trị trả về; `name` chỉ
   chứa phần người dùng gõ.
3. `int()` nhận chuỗi số nguyên (hoặc số thực để cắt phần lẻ); `float()` nhận
   chuỗi số nguyên hoặc số thập phân. `int("20")` → `20`; `float("20")` →
   `20.0`; `float("12.5")` → `12.5`; `int("12.5")` báo
   `ValueError: invalid literal for int() with base 10: '12.5'`.
4. `int()` chỉ nhận chuỗi biểu diễn số nguyên, dấu chấm làm nó không hiểu.
   Giữ phần thập phân: dùng `float("12.5")`. Bỏ phần lẻ: đổi qua float rồi
   cắt, `int(float("12.5"))` → `12`. Đáp án sai thường gặp: nghĩ `int("12.5")`
   làm tròn thành `13`.
5. `TypeError` khi dùng sai kiểu trong phép toán, ví dụ `input()` trả chuỗi
   rồi `age + 1` báo `TypeError: can only concatenate str (not "int") to
   str`. `ValueError` khi ép kiểu nhưng nội dung không hợp lệ, ví dụ
   `int("hai mươi")` hoặc `int("12.5")`.
6. Ví dụ:
   ```python
   age = int(input("Tuổi: "))
   print(f"Năm sau bạn {age + 1} tuổi.")
   ```
   Chỉ cần ép kiểu một lần lúc nhập.
7. In `Tổng: 37.5`. Nếu dùng `int()` cho `12.5` thì báo `ValueError: invalid
   literal for int() with base 10: '12.5'`. Đáp án sai thường gặp: in `37`
   vì tưởng `int` tự cắt phần lẻ của chuỗi.
8. `TypeError: can only concatenate str (not "int") to str`, vì `age` là chuỗi
   `"20"`. Sửa: `age = int(input("Tuổi: "))` rồi `print(age + 1)`.
9. `ValueError: invalid literal for int() with base 10: '12.5'`. Sửa:
   `price = float(input("Giá: "))`.
10. Sai. `input()` luôn trả về `str`, nên `age` là `"20"`; `age + 1` gây
    `TypeError`. Phải viết `age = int(input("Tuổi: "))` trước khi tính. Đáp án
    sai thường gặp: cho rằng Python tự nhận dạng số từ chuỗi.

</details>
