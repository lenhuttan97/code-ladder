# Quiz: Ngoại lệ

1. Khi một dòng trong `try` gây lỗi, các dòng sau nó trong `try` có chạy không?
   Python đi tiếp tới đâu?
2. Lỗi xảy ra trong hàm `c`, được `b` gọi, `b` được `a` gọi. Chỉ `a` có
   `try`/`except` đúng loại. Chuyện gì xảy ra?
3. **Đoán output.**
   ```python
   def test(text):
       try:
           number = int(text)
       except ValueError:
           print("sai")
       else:
           print("đúng")
       finally:
           print("hết")


   test("5")
   test("x")
   ```
4. **Đoán output.**
   ```python
   def f():
       try:
           return "A"
       finally:
           print("B")


   print(f())
   ```
5. Vì sao `except:` trống nguy hiểm? Nêu một lỗi mà nó che mất.
6. **Tìm lỗi.** Đoạn này định bỏ qua chuỗi sai rồi cộng tiếp, nhưng in ra `1`.
   Sửa thế nào để in `4`?
   ```python
   total = 0
   try:
       for text in ["1", "x", "3"]:
           total = total + int(text)
   except ValueError:
       pass
   print(total)
   ```
7. `int("3.5")`, `[1, 2][9]`, `{"a": 1}["b"]`, `5 / 0`: mỗi biểu thức báo loại
   ngoại lệ nào?
8. Viết hai dòng tạo ngoại lệ `OutOfStockError`, và một dòng báo nó với thông
   báo "hết hàng".
9. Hàm `find_price(name)` không tìm thấy món. Trả về `-1` và `raise` một ngoại
   lệ: chỗ gọi gặp rủi ro gì với cách đầu?
10. **Tìm lỗi.** `raise "sai mật khẩu"` cho ra lỗi nào? Sửa lại.

<details>
<summary>Đáp án gợi ý</summary>

1. Không. Python nhảy tới `except` đúng loại; không có thì lỗi đi ra ngoài.
2. Lỗi thoát khỏi `c`, rồi `b`, và được bắt ở `a`. Phần còn lại của `c` và `b`
   không chạy.
3. `đúng`, `hết`, `sai`, `hết`.
4. `B` rồi `A`. `finally` chạy trước khi hàm trả kết quả về. Đáp án sai thường
   gặp: chỉ in `A`.
5. Nó bắt mọi lỗi, kể cả lỗi lập trình như `NameError` do gõ sai tên, nên
   chương trình cho kết quả sai mà không ai biết.
6. `try` bọc cả vòng lặp nên lỗi ở `"x"` kết thúc vòng lặp. Đưa `try` vào trong:
   ```python
   total = 0
   for text in ["1", "x", "3"]:
       try:
           total = total + int(text)
       except ValueError:
           pass
   print(total)
   ```
7. `ValueError`, `IndexError`, `KeyError`, `ZeroDivisionError`.
8. `class OutOfStockError(Exception):` và `pass` ở dòng dưới;
   `raise OutOfStockError("hết hàng")`.
9. Chỗ gọi quên kiểm tra thì `-1` được cộng vào hóa đơn như giá thật. Ngoại lệ
   không bị bỏ qua im lặng như vậy.
10. `TypeError: exceptions must derive from BaseException`. Sửa:
    `raise ValueError("sai mật khẩu")`.

</details>
