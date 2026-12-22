# Quiz: Hàm

1. Dòng `def` làm gì khi Python chạy qua nó? Khi nào thân hàm mới chạy?
2. Phân biệt tham số và đối số bằng một ví dụ tự viết.
3. Một hàm in đúng kết quả ra màn hình, nhưng `x = ham(5)` lại cho `x` là
   `None`. Chuyện gì đã xảy ra?
4. Điền vào chỗ trống để lời gọi `repeat("ha")` cho `haha` và
   `repeat("ha", 3)` cho `hahaha`:
   ```python
   def repeat(text, ____):
       ____ text * times
   ```
5. **Đoán output.**
   ```python
   def check(n):
       if n > 10:
           return "lớn"
       return "nhỏ"
       print("xong")


   print(check(20))
   print(check(3))
   ```
6. **Đoán output.**
   ```python
   def show(text):
       print(text)


   result = show("A")
   print(result)
   ```
7. **Tìm lỗi.** Đoạn dưới định in `14`. Thực tế nó làm gì? Sửa hàm, giữ nguyên
   dòng cuối.
   ```python
   def add(a, b):
       print(a + b)


   print(add(3, 4) * 2)
   ```
8. **Tìm lỗi.** `def book(room=101, name):` không chạy được. Vì sao, và sửa
   thế nào?
9. **Đoán output.** Giải thích vì sao dòng thứ hai như vậy.
   ```python
   def collect(value, box=[]):
       box.append(value)
       return box


   print(len(collect("a")))
   print(len(collect("b")))
   ```
10. Viết hàm `clamp(value, low=0, high=100)`: nhỏ hơn `low` thì trả về `low`,
    lớn hơn `high` thì trả về `high`, còn lại trả về chính nó. Gọi hàm với giá
    trị 50 và chỉ đổi `high` thành 40.

<details>
<summary>Đáp án gợi ý</summary>

1. `def` ghi nhớ tên hàm và phần thân, chưa chạy thân. Thân chạy mỗi lần có
   lời gọi `tên(...)`. Đáp án sai thường gặp: thân chạy một lần lúc định nghĩa.
2. Trong `def area(width):`, `width` là tham số; trong `area(5)`, `5` là đối
   số.
3. Hàm dùng `print` mà không `return`. Màn hình có chữ, còn chỗ gọi nhận
   `None`.
4. `times=2` và `return`.
5. In `lớn` rồi `nhỏ`. `print("xong")` không bao giờ chạy vì `return` đã thoát
   hàm trước đó.
6. In `A` rồi `None`: lời gọi `show("A")` in `A`, sau đó `result` nhận `None`.
   Đáp án sai thường gặp: `A` hai lần.
7. In `7`, rồi báo
   `TypeError: unsupported operand type(s) for *: 'NoneType' and 'int'`. Đổi
   `print(a + b)` thành `return a + b`; dòng cuối khi đó in `14`.
8. Tham số không có mặc định (`name`) đứng sau tham số có mặc định (`room`),
   Python báo `SyntaxError`. Sửa: `def book(name, room=101):`.
9. In `1` rồi `2`. List mặc định được tạo một lần lúc định nghĩa hàm nên hai
   lần gọi dùng chung. Đáp án sai thường gặp: `1` rồi `1`.
10. ```python
    def clamp(value, low=0, high=100):
        if value < low:
            return low
        if value > high:
            return high
        return value


    print(clamp(50, high=40))
    ```
    In `40`. Phải truyền `high` theo tên; `clamp(50, 40)` gán 40 cho `low` và
    trả về `50`.

</details>
