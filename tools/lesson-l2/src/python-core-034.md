title: Dunder method: đối tượng dùng được như kiểu có sẵn
+ https://docs.python.org/3/library/functools.html#functools.total_ordering

# Mục tiêu

Sau bài này, người học làm được:

1. Nối mỗi cú pháp (`+`, `==`, `len()`, `[...]`) với dunder method tương ứng.
2. Viết `__repr__` hữu ích cho việc gỡ lỗi, và phân biệt với `__str__`.
3. Nạp chồng toán tử mà không thay đổi các toán hạng.
4. Trả về `NotImplemented` đúng lúc, và giữ `__eq__` khớp với `__hash__`.

# Giải thích

Bài 028 ghi đè phương thức của lớp cha. Bài 031 và 033 đã dùng `__iter__`, `__enter__`. Các tên có hai gạch dưới ở mỗi đầu gọi là **dunder method**
(double underscore). Bạn hiếm khi gọi chúng trực tiếp; **Python gọi chúng** khi gặp một cú pháp nhất định.

| Bạn viết | Python gọi |
|---|---|
| `a + b` | `a.__add__(b)` |
| `a == b`, `a < b` | `a.__eq__(b)`, `a.__lt__(b)` |
| `print(a)`, `repr(a)` | `a.__str__()`, `a.__repr__()` |
| `len(a)`, `x in a` | `a.__len__()`, `a.__contains__(x)` |
| `a[i]`, `a[i] = v` | `a.__getitem__(i)`, `a.__setitem__(i, v)` |
| `a(x)` | `a.__call__(x)` |

Nhờ vậy, một kiểu do bạn viết hoạt động với `sorted`, `max`, `sum`, `in` và mọi thứ có sẵn.

## `__repr__` cho lập trình viên, `__str__` cho người dùng

`__repr__` nên trông giống đoạn code tạo ra đối tượng, vì nó hiện trong traceback, trong debugger và khi in một danh sách. `__str__` là dạng đẹp để hiển thị. Chỉ viết
được một thì viết `__repr__`: thiếu `__str__`, Python dùng `__repr__` thay.

## `NotImplemented`

Khi không biết cách cộng với kiểu kia, **trả về** `NotImplemented` (không `raise`). Python sẽ thử hỏi phía bên kia, qua `__radd__`. Cả hai bên đều không biết thì Python tự ném
`TypeError` với thông báo rõ ràng.

# Ví dụ

## Ví dụ mẫu (I Do): kiểu tiền tệ

`money.py`:

@@code money.py

Lý do của từng quyết định:

- `__add__` tạo `Money` **mới**. Không ai muốn `a + b` làm đổi `a`.
- Cộng VND với USD là vô nghĩa, nên báo lỗi ngay thay vì cho ra con số sai.
- `__rmul__` phục vụ `2 * tea`: `int` không biết nhân với `Money`, nên Python hỏi bên phải.
- `total_ordering` suy ra `<=`, `>`, `>=` từ `__eq__` và `__lt__`.
- Hai đối tượng bằng nhau phải có cùng hash. Vì vậy `__hash__` dùng đúng các trường mà `__eq__` so sánh.

Dùng thử (`demo.py`):

@@code demo.py

@@out demo.py

Danh sách in bằng `__repr__`, còn `print(tea + cake)` dùng `__str__`.

## Đối tượng như một dãy

@@code container.py

Kết quả của `container.py`:

@@out container.py

Lớp không có `__iter__` nhưng vẫn lặp được, vì Python thử `__getitem__(0)`, `__getitem__(1)`, ... cho tới khi gặp `IndexError`. Có `__len__` thì đối tượng rỗng được coi là sai trong `if`.

## Cùng làm (We Do): vectơ hai chiều

```python
class Vector:
    ...
    def ____(self):
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return ____
        return ____ == ____

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return ____
```

Gợi ý: so hai tuple gọn hơn so từng trường. `__add__` có được sửa `self.x` không?

Đáp án (`we_do.py`):

@@code we_do.py

@@out we_do.py

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_money.py`.

1. `Temperature`: sắp xếp được bằng `sorted`. Chỉ cần thêm phương thức so sánh nào?
2. `Cart`: dùng `cart["tea"] = 2`, `cart["tea"]`, `del cart["tea"]`, `len(cart)`. Sản phẩm chưa có thì trả về 0; số lượng không dương thì báo lỗi.
3. `Multiplier(3)` dùng được như hàm: `Multiplier(3)(5) == 15`.

@@code you_do.py

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

1. **Viết `__eq__` mà quên `__hash__`.** Python tự tắt hash của lớp, nên đối tượng không vào được `set` hay làm khóa `dict`. Đó là hành vi cố ý: hash cũ không còn khớp với cách so sánh mới.
2. **Không kiểm tra kiểu trong `__eq__`.** So với `None` hay kiểu khác sẽ lỗi thay vì trả về `False`. Trả về `NotImplemented` thì Python tự cho ra `False`.
3. **Sửa toán hạng trong `__add__`.** `a + b` làm `a` thay đổi. Chỉ `+=` (`__iadd__`) mới được phép làm vậy.
4. **Nạp chồng cho vui.** `user1 + user2` nghĩa là gì? Nếu người đọc phải mở code ra xem, hãy dùng một phương thức có tên.

# Tóm tắt

- Cú pháp có sẵn gọi dunder method tương ứng của đối tượng.
- Luôn viết `__repr__`; thêm `__str__` khi cần dạng hiển thị khác.
- Toán tử tạo đối tượng mới, không sửa toán hạng.
- Kiểu lạ thì trả về `NotImplemented`.
- `__eq__` và `__hash__` phải dùng cùng các trường.

Bài tiếp theo: `035-enums`, một kiểu có số giá trị cố định.
=====QUIZ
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
