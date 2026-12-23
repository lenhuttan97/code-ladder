title: Dataclass: lớp dữ liệu không cần viết lặp

# Mục tiêu

Sau bài này, người học làm được:

1. Đổi một lớp chỉ chứa dữ liệu sang `@dataclass` và nói được nó tự viết giúp những phương thức nào.
2. Đặt giá trị mặc định đúng cách cho `list` và `dict` bằng `default_factory`.
3. Tạo lớp bất biến với `frozen=True` và kiểm tra dữ liệu trong `__post_init__`.
4. Chọn giữa dataclass, `dict`, tuple và lớp thường.

# Giải thích

Bài 034 viết `__init__`, `__repr__`, `__eq__` bằng tay. Với lớp chỉ chứa dữ liệu, ba phương thức đó luôn theo một khuôn, và thêm một trường là phải sửa ba chỗ. Quên một chỗ thì `==` cho kết quả
sai mà không có lỗi nào.

Bài 038 đã dùng type hint cho tham số. **Dataclass** đọc type hint đặt trong thân lớp, coi mỗi dòng `tên: kiểu` là một **trường**, rồi tự viết các phương thức đó.

| Tùy chọn | Tác dụng |
|---|---|
| `@dataclass` | có `__init__`, `__repr__`, `__eq__` |
| `order=True` | thêm `<`, `<=`, `>`, `>=`, so các trường từ trên xuống |
| `frozen=True` | không cho gán lại trường; băm được, nên dùng làm khóa `dict` được |
| `kw_only=True` | bắt buộc gọi bằng tên tham số |
| `slots=True` | tốn ít bộ nhớ hơn, và chặn gán nhầm tên trường |

Python **không kiểm tra** type hint khi chạy. Đó là việc của công cụ như mypy.

# Ví dụ

## Ví dụ mẫu (I Do): viết tay và dataclass

@@code demo.py

Kết quả của `demo.py`:

@@out demo.py

- 15 dòng viết tay thành 4 dòng, và không thể quên cập nhật `__eq__` khi thêm trường.
- `field(default_factory=list)` gọi `list()` cho **mỗi** đối tượng mới, nên các sản phẩm không dùng chung một danh sách.
- `replace` tạo bản sao có sửa vài trường, còn bản gốc giữ nguyên.

## Bất biến và kiểm tra dữ liệu

@@code frozen.py

Kết quả của `frozen.py`:

@@out frozen.py

- `1.10` mới hơn `1.2`: các trường được so như số, không phải như chuỗi.
- `__post_init__` chạy ngay sau `__init__`. Kiểm tra ở đây thì không thể tồn tại một `Version` sai.
- Lớp dataclass vẫn là lớp thường, nên thêm phương thức và `property` thoải mái.

`frozen` chỉ chặn việc gán lại trường. Nếu trường là một `list`, vẫn thêm phần tử vào danh sách đó được. Muốn bất biến thật thì dùng `tuple`.

## Cùng làm (We Do): đơn hàng

`note` chỉ là ghi chú, nên hai đơn khác nhau ở `note` vẫn được coi là bằng nhau. Mỗi đơn có `dict` số lượng riêng:

```python
@dataclass
class Order:
    customer: str
    quantities: dict[str, int] = ____
    note: str = field(default="", ____)

    def add(self, product, quantity=1):
        self.quantities[product] = ____ + quantity
```

Gợi ý: `field` có tham số quyết định trường nào tham gia vào `==`. Sản phẩm chưa có trong đơn thì số lượng cũ là bao nhiêu?

Đáp án (`we_do.py`):

@@code we_do.py

@@out we_do.py

## Tự làm (You Do)

Lời giải nằm trong `you_do.py`, kiểm tra bằng `test_you_do.py`.

1. `Point`: bất biến, dùng làm khóa `dict` được, có `distance_to`.
2. `Rectangle`: `area` được tính tự động và không truyền vào được; cạnh không dương thì báo lỗi.
3. `Settings`: chỉ gọi bằng tên tham số, không để lộ `password` khi in, và tạo được từ một `dict` có thể thừa khóa.

@@code you_do.py

`repr=False` ở bài 3 giữ mật khẩu không lọt vào log khi ai đó in đối tượng.

## Chọn kiểu nào?

- Dữ liệu có hình dạng cố định, dùng ở nhiều nơi: dataclass.
- Khóa không biết trước (đếm từ, bảng tra): `dict`.
- Hai, ba giá trị trả về từ một hàm, dùng ngay: tuple.
- Đối tượng chủ yếu là hành vi, giấu trạng thái bên trong: lớp thường.

# Lỗi hay gặp

@@code misconceptions.py

Kết quả của `misconceptions.py`:

@@out misconceptions.py

1. **Mặc định là `[]`.** Dataclass từ chối ngay, vì mọi đối tượng sẽ dùng chung một danh sách. Dùng `field(default_factory=list)`.
2. **Trường bắt buộc đứng sau trường có mặc định.** Giống quy tắc của tham số hàm. Đổi thứ tự, hoặc dùng `kw_only=True`.
3. **Tưởng kiểu được kiểm tra.** `Price("ten")` tạo được bình thường. Kiểm tra trong `__post_init__`, hoặc dùng thư viện như Pydantic ở nơi nhận dữ liệu từ ngoài.
4. **Quên ghi kiểu.** `amount = 0` không có `: int` thì không phải là trường: nó không xuất hiện trong `__init__`, `repr` hay `==`.

# Tóm tắt

- `@dataclass` sinh `__init__`, `__repr__`, `__eq__` từ các dòng `tên: kiểu`.
- Giá trị mặc định thay đổi được thì dùng `default_factory`.
- `frozen=True` cho giá trị bất biến và băm được; `__post_init__` để kiểm tra.
- Type hint không được kiểm tra lúc chạy.

Bài tiếp theo: `040-pytest-basics`, viết test tự động cho các hàm và lớp của bạn.
=====QUIZ
# Quiz: Dataclass

Trả lời mà không mở lại bài.

1. `@dataclass` tự viết những phương thức nào?
2. Vì sao `tags: list = []` bị từ chối? Viết lại cho đúng.
3. Đoán kết quả: `Money(5) == Money(5)` khi `Money` là dataclass, và khi là lớp thường không có `__eq__`.
4. Bạn cần dùng tọa độ `(x, y)` làm khóa `dict`. Cần tùy chọn nào? Vì sao mặc định không được?
5. Đặt việc kiểm tra "giá phải dương" ở đâu để không thể tạo ra đối tượng sai?
6. `User(name=123)` với `name: str` có báo lỗi khi chạy không? Công cụ nào phát hiện?
7. Tìm lỗi:

   ```python
   @dataclass
   class Item:
       price: int = 0
       name: str
   ```

8. `frozen=True` với trường `tags: list`. `item.tags.append("x")` có chạy không? Muốn chặn thì làm gì?

<details><summary>Đáp án gợi ý</summary>

1. `__init__`, `__repr__`, `__eq__`; thêm so sánh khi `order=True`.
2. Mọi đối tượng sẽ dùng chung danh sách đó. `tags: list = field(default_factory=list)`.
3. `True`; `False` (lớp thường so theo danh tính).
4. `frozen=True`. Có `__eq__` mà không `frozen` thì Python tắt hash.
5. Trong `__post_init__`.
6. Không. mypy hoặc công cụ kiểm tra kiểu tương tự.
7. Trường bắt buộc đứng sau trường có mặc định: `TypeError`. Đưa `name` lên trước.
8. Chạy được: chỉ việc gán lại trường bị chặn. Dùng `tuple`.

</details>
