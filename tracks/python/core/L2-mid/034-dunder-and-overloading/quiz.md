# Quiz: Dunder method

Trả lời mà không mở lại bài.

1. Python gọi phương thức nào khi gặp `len(x)`, `x[2]`, `x == y`, `x(5)`?
2. `__repr__` và `__str__` khác nhau ở mục đích nào? `print([a])` dùng cái nào cho `a`?
3. Vì sao `__add__` nên **trả về** `NotImplemented` thay vì `raise TypeError`?
4. `3 * price` báo `TypeError` nhưng `price * 3` chạy được. Thiếu gì?
5. Lớp có `__eq__` so `email`. Viết `__hash__` phù hợp. Điều gì hỏng nếu `__hash__` dùng `id`?
6. Tìm lỗi:

   ```python
   def __add__(self, other):
       self.total += other.total
       return self
   ```

7. Muốn `sorted(items)` chạy được, lớp tối thiểu cần gì? Nêu một cách không phải sửa lớp.
8. `if cart:` cho giỏ rỗng trả về `False`. Phương thức nào quyết định?

<details><summary>Đáp án gợi ý</summary>

1. `__len__`, `__getitem__`, `__eq__`, `__call__`.
2. `__repr__` cho lập trình viên, `__str__` để hiển thị. Danh sách dùng `__repr__` của phần tử.
3. Để Python còn hỏi toán hạng bên kia (`__radd__`), rồi tự báo `TypeError` nếu không ai biết.
4. `__rmul__`.
5. `return hash(self.email)`. Dùng `id` thì hai đối tượng bằng nhau có hash khác nhau, nên `set` giữ cả hai.
6. Sửa toán hạng trái. Phải tạo đối tượng mới.
7. `__lt__`. Hoặc truyền `key=` cho `sorted`.
8. `__len__` (hoặc `__bool__` nếu có).

</details>
