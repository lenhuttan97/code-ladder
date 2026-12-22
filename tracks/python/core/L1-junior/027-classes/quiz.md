# Quiz: Lớp và đối tượng

1. Phân biệt lớp và đối tượng bằng một ví dụ của bạn.
2. `__init__` chạy khi nào? `self` ở đâu ra?
3. Trong `__init__`, `self.age = age` và `age = age` khác nhau thế nào?
4. **Đoán output.**
   ```python
   class Box:
       def __init__(self, size):
           self.size = size

       def grow(self):
           self.size = self.size + 1


   a = Box(1)
   b = Box(5)
   a.grow()
   print(a.size, b.size)
   ```
5. **Đoán output.**
   ```python
   class Box:
       def __init__(self, size):
           self.size = size


   a = Box(1)
   b = a
   b.size = 9
   print(a.size)
   ```
6. **Tìm lỗi.** Báo gì, sửa sao?
   ```python
   class Dog:
       def bark(self):
           print("gâu")


   Dog.bark()
   ```
7. **Tìm lỗi.** Hai giỏ hàng của hai khách lại có chung món. Dòng nào gây ra?
   ```python
   class Cart:
       items = []

       def add(self, item):
           self.items.append(item)
   ```
8. Vì sao nên bán hàng qua `product.sell(3)` thay vì
   `product.stock = product.stock - 3`?
9. Khi nào một dict là đủ, chưa cần viết lớp?
10. Viết lớp `Stopwatch` có thuộc tính `laps` (list), phương thức `add_lap(seconds)`
    và `best()` trả về vòng nhanh nhất.

<details>
<summary>Đáp án gợi ý</summary>

1. Ví dụ lớp `Student` mô tả mọi học sinh có tên và điểm; `Student("Lan", 9)` là
   một đối tượng.
2. Khi gọi tên lớp để tạo đối tượng. Python tự đưa đối tượng mới vào `self`.
3. `self.age = age` cất vào đối tượng; `age = age` chỉ gán lại biến cục bộ, hết hàm
   là mất.
4. `2 5`. Mỗi đối tượng có `size` riêng.
5. `9`. `b = a` không tạo đối tượng mới, hai tên cùng trỏ một đối tượng (giống
   list ở bài 010). Đáp án sai thường gặp: `1`.
6. `TypeError: Dog.bark() missing 1 required positional argument: 'self'`. Gọi trên
   lớp nên không có đối tượng nào được đưa vào. Sửa: `Dog().bark()`.
7. `items = []` ở mức lớp nên mọi giỏ dùng chung. Chuyển thành `self.items = []`
   trong `__init__`.
8. `sell` kiểm tra đủ hàng; sửa thẳng thuộc tính thì bỏ qua quy tắc và kho có thể
   âm.
9. Khi chỉ gom vài giá trị để đọc, không có quy tắc hay thao tác đi kèm.
10. ```python
    class Stopwatch:
        def __init__(self):
            self.laps = []

        def add_lap(self, seconds):
            self.laps.append(seconds)

        def best(self):
            return min(self.laps)
    ```

</details>
