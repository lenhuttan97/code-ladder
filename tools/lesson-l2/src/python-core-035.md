title: Enum: tập giá trị cố định, có tên
+ https://docs.python.org/3/howto/enum.html

# Mục tiêu

Sau bài này, người học làm được:

1. Thay các chuỗi hoặc số rời rạc bằng một lớp `Enum`.
2. Đổi qua lại giữa thành viên enum và dữ liệu thô (JSON, cơ sở dữ liệu).
3. Đặt hành vi liên quan vào trong enum.
4. Chọn giữa `Enum`, `IntEnum` và `StrEnum`.

# Giải thích

Bài 028 dùng lớp để mô hình hóa đối tượng. Có những thứ đơn giản hơn: trạng thái đơn hàng chỉ có thể là một trong ba giá trị. Nhiều chương trình lưu nó bằng chuỗi
`"paid"`. Gõ nhầm thành `"piad"` thì Python không phản đối gì, và điều kiện âm thầm sai.

**Enum** (enumeration) là một kiểu mà bạn liệt kê hết các giá trị hợp lệ. Mỗi giá trị là một **thành viên**, có `name` (tên trong code) và `value` (dữ liệu đi kèm).

- Gõ nhầm tên thì có `AttributeError` ngay.
- Dữ liệu lạ từ bên ngoài thì có `ValueError` ngay tại chỗ đọc vào.
- Đọc chữ ký hàm là biết có những lựa chọn nào.

Mỗi thành viên chỉ tồn tại **một lần**, nên so sánh bằng `is` hay `==` đều được.

# Ví dụ

## Ví dụ mẫu (I Do): trạng thái đơn hàng

@@code demo.py

Kết quả của `demo.py`:

@@out demo.py

- `OrderStatus("cancelled")` đổi dữ liệu thô thành enum. Làm việc này ở **ranh giới**, tức lúc đọc JSON hay đọc từ cơ sở dữ liệu, rồi bên trong chỉ dùng enum.
- `.value` đi chiều ngược lại, khi ghi ra ngoài.
- `status == "paid"` là `False`: thành viên enum không phải là chuỗi.

## Hành vi đi cùng dữ liệu

`behaviour.py` thêm quy tắc chuyển trạng thái:

@@code behaviour.py

@@out behaviour.py

`auto()` tự đánh số khi giá trị không quan trọng. Đừng dùng `auto()` cho enum được lưu ra ngoài: chèn thêm một thành viên vào giữa sẽ đổi số của các thành viên sau.

## `IntEnum` và `StrEnum`

@@code number_and_text.py

Kết quả của `number_and_text.py`:

@@out number_and_text.py

Thành viên `IntEnum` **là** một số, `StrEnum` (từ Python 3.11) **là** một chuỗi. Chúng tiện khi ghi JSON hoặc khi code cũ đang so với số hay chuỗi. Đổi lại, chúng so được với mọi số và
chuỗi khác, nên mất bớt sự an toàn. Mặc định hãy chọn `Enum`.

## Cùng làm (We Do): cỡ ly

Mỗi cỡ có mã và phụ thu. Giá trị của thành viên có thể là tuple, và `__init__` tách nó ra thành thuộc tính:

```python
class Size(Enum):
    SMALL = ("S", 0)
    LARGE = ____

    def __init__(self, ____, ____):
        self.code = code
        self.extra_price = extra_price


def drink_price(base, size):
    return base + ____
```

Gợi ý: hàm `drink_price` không cần câu `if` nào.

Đáp án (`we_do.py`):

@@code we_do.py

@@out we_do.py

Thêm cỡ mới chỉ là thêm một dòng trong enum. So với chuỗi `if size == "S": ... elif ...` rải rác nhiều nơi, không có chỗ nào để sót.

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_you_do.py`.

1. `Weekday` với thuộc tính `is_weekend` và phương thức `next()`; sau `SUN` là `MON`.
2. `Channel.parse(text)`: nhận cả `" SMS "`, và khi sai thì báo lỗi có liệt kê giá trị hợp lệ.
3. `Permission`: một người có thể có **nhiều** quyền cùng lúc. Tìm hiểu `Flag` và toán tử `|`.

@@code you_do.py

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

1. **Dùng chuỗi rời rạc.** Đơn đã trả tiền mà vẫn `waiting`, vì trong hàm gõ nhầm `"piad"`. Với enum, gõ nhầm tên thành viên là lỗi ngay.
2. **Hai thành viên cùng giá trị.** `DONE` chỉ là tên khác của `PAID`, và không xuất hiện khi lặp. Thêm `@enum.unique` để bị báo lỗi khi vô tình trùng.
3. **So enum với giá trị thô.** `Status.PAID == "paid"` là `False` và không có cảnh báo. Đổi dữ liệu sang enum trước khi so.

# Tóm tắt

- Enum liệt kê mọi giá trị hợp lệ và báo lỗi sớm khi gõ nhầm.
- `Lớp(value)` để đọc vào, `.value` để ghi ra.
- Quy tắc liên quan tới các giá trị đặt trong enum.
- `IntEnum`, `StrEnum` khi cần hoạt động như số hoặc chuỗi; còn lại dùng `Enum`.
- `Flag` khi có thể chọn nhiều giá trị cùng lúc.

Bài tiếp theo: `036-regex`, tìm và trích dữ liệu trong chuỗi theo mẫu.
=====QUIZ
# Quiz: Enum

Trả lời mà không mở lại bài.

1. Nêu hai lỗi mà enum phát hiện được còn chuỗi thì không.
2. `name` và `value` của `Color.RED = "#ff0000"` là gì?
3. JSON trả về `{"status": "paid"}`. Viết dòng đổi nó thành enum. Giá trị lạ thì sao?
4. `Status.PAID == "paid"` cho kết quả gì nếu `Status` kế thừa `Enum`? Nếu kế thừa `StrEnum`?
5. Vì sao không nên dùng `auto()` cho enum được lưu vào cơ sở dữ liệu?
6. Đoán kết quả của `len(list(Level))`:

   ```python
   class Level(Enum):
       LOW = 1
       BASIC = 1
       HIGH = 2
   ```

7. Người dùng có thể vừa được đọc vừa được ghi. Vì sao `Enum` thường không đủ? Dùng gì?
8. Hàm có năm nhánh `if size == ...` để tính phụ thu. Viết lại thế nào để thêm cỡ mới không phải sửa hàm?

<details><summary>Đáp án gợi ý</summary>

1. Gõ nhầm tên (`AttributeError`), và dữ liệu ngoài danh sách (`ValueError`).
2. `"RED"` và `"#ff0000"`.
3. `status = OrderStatus(data["status"])`; giá trị lạ ném `ValueError`.
4. `False`; `True`.
5. Số phụ thuộc thứ tự khai báo; chèn thêm thành viên làm dữ liệu cũ đổi nghĩa.
6. 2: `BASIC` là tên khác của `LOW`.
7. Một biến enum chỉ giữ một thành viên. Dùng `Flag`, hoặc một `set` các thành viên.
8. Đặt phụ thu vào từng thành viên, rồi hàm đọc `size.extra_price`.

</details>
