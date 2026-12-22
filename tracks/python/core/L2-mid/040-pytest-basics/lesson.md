---
title: "pytest cơ bản: để máy kiểm tra code giúp bạn"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L2-mid/038-type-hints
status: verified
scene3d: null
sources:
  - https://docs.pytest.org/en/stable/getting-started.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết test bằng hàm `test_...` và `assert`, chạy bằng `pytest`.
2. Đọc báo cáo khi test hỏng để biết giá trị nào sai.
3. Kiểm tra rằng một hàm ném đúng lỗi.
4. Chọn trường hợp đáng test, gồm cả biên và lỗi.

# Giải thích

Bạn sửa một hàm rồi chạy thử bằng tay vài lần. Tuần sau sửa tiếp, và quên thử lại trường hợp cũ. **Test tự động** là những lần chạy thử đó, viết thành code và chạy lại được trong một giây.

Các bài trước dùng `unittest` có sẵn trong Python. **pytest** là thư viện phổ biến nhất hiện nay, viết gọn hơn: không cần class, chỉ cần `assert`.

## pytest tìm test thế nào?

- File tên `test_*.py`.
- Bên trong, các hàm tên `test_*`.

Không đúng tên thì pytest **bỏ qua mà không báo gì**.

## Ba phần của một test

1. **Chuẩn bị**: tạo dữ liệu.
2. **Làm**: gọi đúng một việc.
3. **Kiểm tra**: `assert` kết quả.

Tên test là một câu nói điều được mong đợi: `test_rejects_non_positive_price`. Khi nó hỏng, chỉ đọc tên cũng biết cái gì hỏng.

## Test cái gì?

Với mỗi hàm, tự hỏi: trường hợp thường, trường hợp **biên** (rỗng, 0, một phần tử, bằng nhau), và đầu vào **sai**.

# Ví dụ

Cài đặt: `uv add --dev pytest`, hoặc `pip install -r requirements.txt`.

## Ví dụ mẫu (I Do): giỏ hàng

`cart.py`:

```python
# module: code under test
class Cart:
    def __init__(self):
        self._prices = {}

    def add(self, name, price):
        if price <= 0:
            raise ValueError(f"price must be positive, got {price}")
        self._prices[name] = price

    @property
    def total(self):
        return sum(self._prices.values())

    def discounted(self, percent):
        return self.total * (100 - percent) / 100
```

`test_cart.py`:

```python
import pytest

from cart import Cart


def test_new_cart_is_empty():
    assert Cart().total == 0


def test_total_adds_prices():
    cart = Cart()
    cart.add("trà", 30_000)
    cart.add("bánh", 45_000)
    assert cart.total == 75_000


def test_rejects_non_positive_price():
    cart = Cart()
    with pytest.raises(ValueError, match="must be positive, got 0"):
        cart.add("quà", 0)
    assert cart.total == 0


def test_discount():
    cart = Cart()
    cart.add("trà", 0.1)
    cart.add("đá", 0.2)
    assert cart.discounted(0) == pytest.approx(0.3)
```

- `pytest.raises` đạt khi khối bên trong ném đúng loại lỗi. `match` kiểm tra thêm thông điệp.
- Sau khi bị từ chối, giỏ vẫn phải bằng 0. Dòng đó bắt được lỗi "báo lỗi nhưng vẫn thêm vào".
- `0.1 + 0.2` không đúng bằng `0.3`, nên dùng `pytest.approx`.

Chạy thử (`demo.sh`):

```
$ pytest -v
test_cart.py::test_new_cart_is_empty PASSED
test_cart.py::test_total_adds_prices PASSED
test_cart.py::test_rejects_non_positive_price PASSED
test_cart.py::test_discount PASSED
$ pytest -q
....                                                                                         [100%]
4 passed
$ pytest -k discount
.                                                                                            [100%]
1 passed, 3 deselected
```

`-v` hiện tên từng test, `-q` hiện gọn, `-k` lọc theo tên. Thêm `-x` để dừng ở lỗi đầu tiên, và `--lf` để chỉ chạy lại các test vừa hỏng.

## Khi test hỏng

Thư mục `failing/` có hai test hỏng thật:

```python
def apply_discount(price, percent):
    return price - percent


def test_ten_percent():
    assert apply_discount(200, 10) == 180


def test_order():
    order = {"customer": "Lan", "items": ["trà", "bánh"]}
    assert order == {"customer": "Lan", "items": ["trà", "sữa"]}
```

```
FF                                                                                           [100%]
============================================= FAILURES =============================================
_________________________________________ test_ten_percent _________________________________________

    def test_ten_percent():
>       assert apply_discount(200, 10) == 180
E       assert 190 == 180
E        +  where 190 = apply_discount(200, 10)

failing/test_failures.py:6: AssertionError
____________________________________________ test_order ____________________________________________

    def test_order():
        order = {"customer": "Lan", "items": ["trà", "bánh"]}
>       assert order == {"customer": "Lan", "items": ["trà", "sữa"]}
E       AssertionError: assert {'customer': ...trà', 'bánh']} == {'customer': ...'trà', 'sữa']}
E         
E         Omitting 1 identical items, use -vv to show
E         Differing items:
E         {'items': ['trà', 'bánh']} != {'items': ['trà', 'sữa']}
E         Use -v to get more diff

failing/test_failures.py:11: AssertionError
===================================== short test summary info ======================================
FAILED failing/test_failures.py::test_ten_percent - assert 190 == 180
FAILED failing/test_failures.py::test_order - AssertionError: assert {'customer': ...trà', 'bánh'...
2 failed
```

Cách đọc:

- Dòng `>` là dòng hỏng; các dòng `E` giải thích vì sao.
- `assert 190 == 180`: hàm trả về 190, và `where 190 = apply_discount(200, 10)` cho biết nó đến từ đâu. Hàm đang trừ 10 đồng thay vì 10 phần trăm.
- Với `dict`, pytest chỉ ra đúng khóa khác nhau.

## Cùng làm (We Do): từ dài nhất

`longest(words)` trả về từ dài nhất, nhiều từ bằng nhau thì lấy từ đầu tiên, danh sách rỗng thì ném `ValueError`:

```python
def test_longest_returns_first_when_tied():
    assert longest(["an", "bình", "dung"]) == ____


def test_longest_needs_words():
    with ____(____):
        longest([])
```

Gợi ý: `"bình"` và `"dung"` dài mấy chữ?

Đáp án: `"bình"`; `pytest.raises(ValueError)`.

## Tự làm (You Do)

1. Viết **test trước** cho `slug(title)`: `"Học Python"` thành `"học-python"`. Nghĩ thêm trường hợp thừa khoảng trắng. Rồi mới viết hàm.
2. Viết đủ test cho `longest` ở trên.
3. Cố ý sửa sai một dòng trong `cart.py`. Có test nào hỏng không? Nếu không, còn thiếu test gì?

`test_word_tools.py`, kiểm tra các hàm trong `word_tools.py`:

```python
import pytest

from word_tools import longest, slug


def test_slug_joins_words():
    assert slug("Học Python") == "học-python"


def test_slug_ignores_extra_spaces():
    assert slug("  Học   Python ") == "học-python"


def test_longest_returns_first_when_tied():
    assert longest(["an", "bình", "dung"]) == "bình"


def test_longest_needs_words():
    with pytest.raises(ValueError):
        longest([])
```

Bài 3 là cách rẻ nhất để kiểm tra chính bộ test của bạn.

# Lỗi hay gặp

`misconceptions/test_wrong.py` có ba "test" đều sai, và không cái nào hỏng:

```python
import pytest


def check_email():
    assert "@" in "lan"


def test_returns_instead_of_asserting():
    return 1 + 1 == 3


def test_raises_block_is_too_big():
    with pytest.raises(ValueError):
        number = int("x")
        assert number == 999
```

```
  /usr/local/lib/python3.14/site-packages/_pytest/python.py:191: PytestReturnNotNoneWarning: Test functions should return None, but misconceptions/test_wrong.py::test_returns_instead_of_asserting returned <class 'bool'>.
2 passed, 1 warning
```

1. **Tên không bắt đầu bằng `test_`.** `check_email` không hề được chạy: chỉ có 2 test, không phải 3.
2. **`return` thay vì `assert`.** pytest chỉ cảnh báo, test vẫn đạt.
3. **Nhét quá nhiều vào khối `raises`.** Dòng `int("x")` đã ném lỗi, nên `assert` phía sau không bao giờ chạy. Chỉ để đúng dòng được mong đợi sẽ lỗi.
4. **So số thực bằng `==`.** Dùng `pytest.approx`.
5. **`ModuleNotFoundError` khi chạy `pytest`.** Đứng ở thư mục gốc của dự án và chạy `python -m pytest`, nó thêm thư mục hiện tại vào đường tìm module.

# Tóm tắt

- File `test_*.py`, hàm `test_*`, kiểm tra bằng `assert`.
- Chuẩn bị, làm một việc, kiểm tra.
- `pytest.raises` cho lỗi, `pytest.approx` cho số thực.
- Báo cáo cho biết giá trị thật và nó đến từ đâu.
- Một test chưa từng hỏng thì chưa chắc đã kiểm tra được gì.

Bài tiếp theo: `041-fixtures-and-parametrize`, bớt lặp lại giữa các test.
