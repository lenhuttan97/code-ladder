# Quiz: Kiểu dữ liệu cơ bản

1. Kể tên bốn kiểu dữ liệu cơ bản và cho một giá trị ví dụ cho mỗi kiểu.
2. `type(3.0)` trả về gì? Vì sao `3.0` vẫn là `float` dù giá trị bằng 3?
3. Phân biệt `42` và `"42"`. Phép nào chạy được với số nhưng không chạy được
   với chuỗi?
4. Viết lệnh Python in độ tuổi 20 cùng với nhãn "Tuổi: " theo hai cách: dùng
   dấu phẩy và dùng `str()`. Vì sao `"Tuổi: " + 20` bị lỗi?
5. `int("42")`, `int(12.9)`, `int("12.5")` lần lượt cho gì? Trường hợp nào
   báo lỗi, lỗi gì?
6. `float("3.14")` và `str(29)` cho kết quả gì? Khi nào bạn cần `str()`?
7. Trong Python, `bool(0)`, `bool(7)`, `bool("")`, `bool("0")` cho gì?
8. **Đoán output.**
   ```python
   quantity = 3
   price = 12.5
   total = quantity * price
   print(total)
   print(type(total))
   ```
   Màn hình in gì?
9. **Tìm lỗi.** Một bạn viết:
   ```python
   age = int("12.5")
   print(age)
   ```
   Python báo lỗi gì? Vì sao? Nêu hai cách sửa (một cách giữ phần thập phân,
   một cách cắt phần lẻ).
10. **Tìm lỗi.** Một bạn muốn in `Số lượng: 4` và viết:
    ```python
    quantity = 4
    print("Số lượng: " + quantity)
    ```
    Python báo gì? Sửa bằng hai cách khác nhau.

<details>
<summary>Đáp án gợi ý</summary>

1. `int`: `20`; `float`: `19.5`; `str`: `"Minh"`; `bool`: `True`. Đáp án sai
   thường gặp: nói `3.0` là `int` hoặc đặt `True` trong nháy.
2. `<class 'float'>`. Dù giá trị bằng 3, cách viết có dấu chấm thập phân nên
   Python lưu là số thực.
3. `42` là số nguyên, `"42"` là chuỗi. `42 + 1` chạy được; `"42" + 1` bị
   `TypeError: can only concatenate str (not "int") to str`.
4. Dấu phẩy: `print("Tuổi:", 20)`. Dùng `str`: `print("Tuổi: " + str(20))`.
   `"Tuổi: " + 20` lỗi vì `+` không nối chuỗi với số nguyên.
5. `int("42")` → `42`; `int(12.9)` → `12` (cắt phần lẻ); `int("12.5")` báo
   `ValueError: invalid literal for int() with base 10: '12.5'`.
6. `float("3.14")` → `3.14`; `str(29)` → `"29"`. Cần `str()` khi phải nối số
   vào chuỗi hoặc in chuỗi ghép.
7. `bool(0)` → `False`; `bool(7)` → `True`; `bool("")` → `False`;
   `bool("0")` → `True` (chuỗi có ký tự `'0'` nên khác rỗng).
8. In `37.5`, rồi `<class 'float'>`. `int * float` cho `float`. Đáp án sai
   thường gặp: nói `375` hoặc `37` vì quên `12.5` là số thực.
9. `ValueError: invalid literal for int() with base 10: '12.5'`. Giữ phần thập
   phân: `float("12.5")`. Cắt phần lẻ: `int(float("12.5"))` (hoặc
   `int(12.5)` nếu đã có số thực).
10. `TypeError: can only concatenate str (not "int") to str`. Sửa: dấu phẩy
    `print("Số lượng:", quantity)` hoặc đổi kiểu
    `print("Số lượng: " + str(quantity))`.

</details>
