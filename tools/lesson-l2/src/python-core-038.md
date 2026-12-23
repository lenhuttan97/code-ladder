title: Type hint: ghi rõ kiểu và để mypy kiểm tra
+ https://mypy.readthedocs.io/en/stable/
+ https://typing.python.org/en/latest/

# Mục tiêu

Sau bài này, người học làm được:

1. Viết type hint cho tham số, giá trị trả về, `list`, `dict` và giá trị có thể là `None`.
2. Chạy mypy, đọc và sửa lỗi nó báo.
3. Giải thích vì sao type hint không làm Python kiểm tra lúc chạy.
4. Chọn kiểu rộng cho tham số và kiểu cụ thể cho giá trị trả về.

# Giải thích

Bài 012 viết hàm như `def total(prices, discount)`. `discount` là `0.1` hay `10`? Truyền chuỗi được không? Muốn biết phải đọc cả thân hàm, và gọi sai thì chỉ biết khi chương trình chạy tới dòng đó.

**Type hint** ghi câu trả lời ngay trên hàm:

```python
def total(prices: list[int], discount: float = 0.0) -> int: ...
```

Python đọc rồi **bỏ qua** các chú thích này. Việc kiểm tra thuộc về công cụ riêng như **mypy**: nó đọc code mà không chạy, và báo chỗ nào kiểu không khớp. Trình soạn thảo cũng dùng chúng để gợi ý.

## Các kiểu hay dùng

| Viết | Ý nghĩa |
|---|---|
| `int`, `str`, `float`, `bool` | giá trị đơn |
| `list[int]`, `dict[str, int]`, `set[str]` | hộp đựng, kèm kiểu bên trong |
| `tuple[str, int]` | đúng hai phần tử, theo thứ tự |
| `str \| None` | chuỗi, hoặc không có gì |
| `Iterable[int]`, `Sequence[int]`, `Mapping[str, int]` | bất cứ thứ gì lặp được; có chỉ số; tra được theo khóa |
| `Callable[[int], str]` | hàm nhận `int`, trả về `str` |

## Rộng khi nhận, cụ thể khi trả

Hàm chỉ lặp qua `prices` thì nhận `Iterable[int]`: người gọi đưa vào list, tuple hay generator đều được. Giá trị trả về thì ghi cụ thể (`dict[str, int]`), để người gọi biết chính xác mình có gì trong tay.

# Ví dụ

Cài mypy trong môi trường ảo của bạn: `uv add --dev mypy` (bài 023), hoặc `pip install -r requirements.txt`.

## Ví dụ mẫu (I Do)

### Code đúng, và code sai

`orders.py`:

@@code orders.py

`broken_types.py` gọi sai có chủ ý:

@@code broken_types.py

Chạy cả hai (`demo.sh`):

@@out demo.sh

Đọc từng lỗi:

- `total("30000")` nguy hiểm vì chuỗi cũng lặp được, nhưng từng phần tử là `str` chứ không phải `int`.
- `name.upper()`: `find_name` có thể trả về `None`. mypy bắt bạn xử lý trường hợp đó. `greeting` trong `orders.py` cho thấy cách làm: sau `if name is None: return`, mypy hiểu `name` chắc chắn là `str`.
- `average` quên trả về khi danh sách rỗng.

Phần trong ngoặc vuông cuối dòng, như `[arg-type]`, là mã lỗi để tra cứu.

### Kiểu theo hình dạng

`shapes.py` có vài công cụ cho dự án lớn hơn:

@@code shapes.py

- **`Protocol`**: "có phương thức `send` như thế này là được". `ConsoleSender` không cần kế thừa gì.
- **`Literal`**: chỉ nhận đúng vài giá trị.
- **`TypedDict`**: `dict` có các khóa cố định, hợp với dữ liệu JSON.
- **`def first[T]`**: `T` là kiểu bất kỳ, nhưng kiểu trả về đi theo kiểu đưa vào.

`misuse.py` dùng sai cả bốn, và mypy bắt được hết (`advanced.sh`):

@@code misuse.py

@@out advanced.sh

## Cùng làm (We Do): đọc cổng từ cấu hình

Biến môi trường có thể không có, hoặc không phải là số:

```python
def parse_port(text: ____, default: int = 8000) -> ____:
    if text is None or not text.isdigit():
        return ____
    return ____
```

Gợi ý: `os.environ.get("PORT")` trả về kiểu gì? Nếu đảo hai điều kiện quanh `or` thì mypy có đồng ý không?

Đáp án: `str | None`, `int`, `default`, `int(text)`. Đảo lại thì `text.isdigit()` chạy trước khi biết `text` có phải `None`, nên mypy báo lỗi, và chương trình cũng hỏng thật.

## Tự làm (You Do)

Thêm type hint rồi chạy `mypy --strict`. Lời giải nằm trong `you_do.py`.

1. `count_words(text)`: đếm số lần xuất hiện của từng từ.
2. `merge(parts)`: cộng nhiều `dict` lại. Tham số nên có kiểu rộng tới đâu?
3. Lấy một file cũ của bạn, thêm type hint cho mọi hàm. mypy tìm ra gì?

@@code you_do.py

@@out solutions.sh

`counts: dict[str, int] = {}` cần ghi kiểu, vì từ `{}` mypy không đoán được bên trong sẽ chứa gì.

# Lỗi hay gặp

1. **Tưởng Python sẽ chặn sai kiểu.** `not_checked.py`:

@@code not_checked.py

@@out not_checked.py

   Hàm nhận chuỗi mà không phàn nàn. Dữ liệu từ bên ngoài vẫn phải tự kiểm tra.

2. **Rải `Any` hoặc `# type: ignore` cho hết lỗi.** `Any` tắt kiểm tra cho mọi thứ nó chạm vào. Nếu thật sự phải bỏ qua, ghi rõ mã lỗi: `# type: ignore[arg-type]`, kèm lý do.
3. **Ghi `list` trống không.** `--strict` đòi kiểu bên trong: `list[int]`.
4. **Ghi `-> str` cho hàm có lúc trả về `None`.** Người gọi tin vào chữ ký và chương trình nổ ở nơi khác. Ghi `str | None`.
5. **Cú pháp cũ trong tài liệu cũ.** `List[int]`, `Optional[str]` từ module `typing` vẫn chạy; bây giờ viết `list[int]` và `str | None`.

# Tóm tắt

- Type hint mô tả hàm nhận gì, trả gì; Python không kiểm tra lúc chạy.
- `mypy --strict` tìm lỗi mà không cần chạy chương trình.
- Giá trị có thể thiếu thì ghi `| None` và xử lý nó.
- Tham số nhận kiểu rộng, kết quả trả kiểu cụ thể.
- `Protocol` cho "miễn là có phương thức này".

Bài tiếp theo: `039-dataclasses`, dùng type hint để sinh ra cả lớp dữ liệu.
=====QUIZ
# Quiz: Type hint

Trả lời mà không mở lại bài.

1. Python làm gì khi bạn gọi `double("ha")` với `def double(n: int) -> int`? Ai phát hiện lỗi này?
2. Viết chữ ký cho hàm nhận danh sách tên và trả về `dict` từ tên sang độ dài.
3. Hàm tìm người dùng, có thể không thấy. Kiểu trả về là gì? Người gọi phải làm gì trước khi dùng?
4. mypy báo `Item "None" of "str | None" has no attribute "upper"`. Nghĩa là gì, sửa thế nào?
5. Vì sao tham số nên là `Iterable[int]` thay vì `list[int]` khi hàm chỉ lặp?
6. `Protocol` khác kế thừa ở điểm nào?
7. `items = []` rồi `items.append(1)`. Vì sao `--strict` có thể đòi ghi kiểu?
8. Đồng nghiệp thêm `# type: ignore` vào 40 dòng cho CI xanh. Vấn đề là gì?

<details><summary>Đáp án gợi ý</summary>

1. Chạy bình thường, trả về `"haha"`. mypy hoặc trình soạn thảo phát hiện.
2. `def lengths(names: Iterable[str]) -> dict[str, int]`.
3. `User | None`. Kiểm tra `is None`.
4. Giá trị có thể là `None`. Thêm nhánh xử lý `None` trước khi gọi.
5. Người gọi truyền được tuple, set, generator; và hàm hứa không sửa danh sách.
6. Chỉ cần có đúng phương thức, không phải khai báo quan hệ với lớp nào.
7. Từ danh sách rỗng không biết kiểu phần tử. `items: list[int] = []`.
8. Lỗi thật vẫn còn, và lỗi mới trên các dòng đó cũng bị che.

</details>
