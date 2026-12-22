---
title: "Fixture và parametrize: test gọn mà vẫn đủ"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L2-mid/040-pytest-basics
status: verified
scene3d: null
sources:
  - https://docs.pytest.org/en/stable/how-to/fixtures.html
  - https://docs.pytest.org/en/stable/how-to/parametrize.html
  - https://docs.pytest.org/en/stable/how-to/monkeypatch.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đưa phần chuẩn bị dùng chung vào fixture, và dọn dẹp bằng `yield`.
2. Chạy một test với nhiều bộ dữ liệu bằng `parametrize`.
3. Dùng các fixture có sẵn: `tmp_path`, `monkeypatch`, `capsys`.
4. Chọn `scope` đúng để các test không ảnh hưởng nhau.

# Giải thích

Sau bài 040, bạn có hai kiểu lặp:

- Mười test đều mở đầu bằng "tạo file tạm, tạo kho, thêm Lan".
- Sáu test giống hệt nhau, chỉ khác con số.

**Fixture** lo kiểu thứ nhất. Nó là hàm chuẩn bị, đánh dấu bằng `@pytest.fixture`. Test nào cần thì **ghi tên nó làm tham số**, và pytest tự gọi rồi đưa kết quả vào. Fixture cũng xin fixture khác theo cách đó.

**`parametrize`** lo kiểu thứ hai: một hàm test, nhiều bộ dữ liệu. Mỗi bộ là một test riêng, hỏng riêng.

## Dọn dẹp

Fixture dùng `yield` thay cho `return`: phần trước chuẩn bị, phần sau dọn dẹp, và phần sau chạy cả khi test hỏng. Giống `@contextmanager` ở bài 033.

## Scope: sống bao lâu?

| `scope` | Tạo mới |
|---|---|
| `"function"` (mặc định) | cho **mỗi test** |
| `"module"` | một lần mỗi file |
| `"session"` | một lần cho cả lượt chạy |

Scope rộng thì nhanh hơn, nhưng các test dùng chung một đối tượng. Chỉ dùng cho thứ đắt tiền và không bị test sửa, như kết nối cơ sở dữ liệu.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): kho tài khoản lưu ra file

`accounts.py`:

```python
# module: code under test
import json
from pathlib import Path


class AccountStore:
    def __init__(self, path):
        self._path = Path(path)

    def balances(self):
        return json.loads(self._path.read_text()) if self._path.exists() else {}

    def deposit(self, name, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        balances = self.balances()
        balances[name] = balances.get(name, 0) + amount
        self._path.write_text(json.dumps(balances))


def grade(score):
    if not 0 <= score <= 10:
        raise ValueError(f"score out of range: {score}")
    if score >= 8:
        return "giỏi"
    return "đạt" if score >= 5 else "chưa đạt"
```

`conftest.py` chứa fixture dùng chung cho mọi file test cùng thư mục, không cần `import`:

```python
import pytest

from accounts import AccountStore


@pytest.fixture
def store(tmp_path):
    return AccountStore(tmp_path / "accounts.json")


@pytest.fixture
def lan(store):
    store.deposit("Lan", 100)
    return "Lan"
```

`test_accounts.py`:

```python
import pytest

from accounts import grade


def test_starts_empty(store):
    assert store.balances() == {}


def test_deposit_adds_up(store, lan):
    store.deposit(lan, 50)
    assert store.balances() == {"Lan": 150}


@pytest.mark.parametrize("amount", [0, -1])
def test_rejects_bad_amount(store, lan, amount):
    with pytest.raises(ValueError):
        store.deposit(lan, amount)
    assert store.balances() == {"Lan": 100}


@pytest.mark.parametrize(
    ("score", "expected"),
    [(10, "giỏi"), (8, "giỏi"), (7.9, "đạt"), (5, "đạt"), (4.9, "chưa đạt"), (0, "chưa đạt")],
)
def test_grade_boundaries(score, expected):
    assert grade(score) == expected


@pytest.mark.parametrize("score", [pytest.param(-0.1, id="too low"), pytest.param(10.1, id="too high")])
def test_grade_rejects(score):
    with pytest.raises(ValueError, match="out of range"):
        grade(score)
```

Kết quả (`demo.sh`):

```
test_accounts.py::test_starts_empty PASSED
test_accounts.py::test_deposit_adds_up PASSED
test_accounts.py::test_rejects_bad_amount[0] PASSED
test_accounts.py::test_rejects_bad_amount[-1] PASSED
test_accounts.py::test_grade_boundaries[10-gi\u1ecfi] PASSED
test_accounts.py::test_grade_boundaries[8-gi\u1ecfi] PASSED
test_accounts.py::test_grade_boundaries[7.9-\u0111\u1ea1t] PASSED
test_accounts.py::test_grade_boundaries[5-\u0111\u1ea1t] PASSED
test_accounts.py::test_grade_boundaries[4.9-ch\u01b0a \u0111\u1ea1t] PASSED
test_accounts.py::test_grade_boundaries[0-ch\u01b0a \u0111\u1ea1t] PASSED
test_accounts.py::test_grade_rejects[too low] PASSED
test_accounts.py::test_grade_rejects[too high] PASSED
```

- `tmp_path` có sẵn trong pytest: mỗi test một thư mục tạm riêng.
- `lan` xin `store`, và trong cùng một test cả hai nhận **cùng** một `store`.
- Bảng điểm test đúng **hai bên mỗi ranh giới**: 8 và 7.9, 5 và 4.9. Lỗi `>` thay vì `>=` sẽ lộ ra ngay.
- pytest viết chữ có dấu trong tên test thành mã, như `gi\u1ecfi` là `giỏi`. `pytest.param(..., id="too low")` đặt tên dễ đọc hơn.

## Vòng đời của fixture

`lifecycle/test_order.py`:

```python
import pytest


@pytest.fixture(scope="module")
def database():
    print("[open database]", end=" ")
    yield "db"
    print("[close database]", end=" ")


@pytest.fixture
def transaction(database):
    print("[begin]", end=" ")
    yield f"{database} transaction"
    print("[rollback]", end=" ")


def test_first(transaction):
    print("first", end=" ")


def test_second(transaction):
    print("second", end=" ")
```

Thứ tự thật sự (`lifecycle.sh`, chạy với `-s` để thấy lệnh in):

```
[open database]
[begin] first .[rollback]
[begin] second .[rollback]
[close database]  2 passed
```

Cơ sở dữ liệu mở một lần; mỗi test có giao dịch riêng và được hủy sau đó. Đây là mẫu phổ biến để test với cơ sở dữ liệu thật mà vẫn sạch.

## Thời gian, biến môi trường, chữ in ra

`reminder.py` phụ thuộc vào giờ hiện tại và biến môi trường:

```python
# module: code that depends on time and environment
import os
import time


def greeting():
    name = os.environ.get("USER_NAME", "bạn")
    hour = time.localtime().tm_hour
    return f"Chào buổi {'sáng' if hour < 12 else 'chiều'}, {name}"


def warn_if_low(stock):
    if stock < 3:
        print("sắp hết hàng")
```

`test_reminder.py`:

```python
import time
from types import SimpleNamespace

import pytest

import reminder


@pytest.mark.parametrize(("hour", "part"), [(11, "sáng"), (12, "chiều")])
def test_greeting(monkeypatch, hour, part):
    monkeypatch.setattr(time, "localtime", lambda: SimpleNamespace(tm_hour=hour))
    monkeypatch.setenv("USER_NAME", "Lan")
    assert reminder.greeting() == f"Chào buổi {part}, Lan"


def test_default_name(monkeypatch):
    monkeypatch.delenv("USER_NAME", raising=False)
    assert reminder.greeting().endswith("bạn")


@pytest.mark.parametrize(("stock", "expected"), [(2, "sắp hết hàng\n"), (3, "")])
def test_warning(capsys, stock, expected):
    reminder.warn_if_low(stock)
    assert capsys.readouterr().out == expected
```

- `monkeypatch` tạm thay thế rồi **tự trả lại** khi test kết thúc.
- `capsys` bắt những gì đã in.

Nếu bạn viết hàm mới, để `hour` là tham số thì còn đơn giản hơn. `monkeypatch` dành cho code khó sửa.

## Cùng làm (We Do): mật khẩu

`is_strong(password)` cần ít nhất 8 ký tự và có chữ số:

```python
@pytest.mark.____(
    ("password", "expected"),
    [
        ("matkhau1", ____),
        ("matkha1", ____),
        ("matkhaudai", ____),
        ("", ____),
    ],
)
def test_is_strong(____, ____):
    assert is_strong(password) is expected
```

Gợi ý: đếm số ký tự của hai dòng đầu. Tên tham số của hàm phải khớp với gì?

Đáp án: `parametrize`; `True`, `False` (7 ký tự), `False` (không có số), `False`; `password, expected`.

## Tự làm (You Do)

1. Viết fixture `csv_file` tạo một file CSV ba dòng trong `tmp_path`, và hai test dùng nó.
2. Viết fixture `working_directory` chuyển vào `tmp_path` rồi trả lại thư mục cũ sau khi test xong. Dùng `yield`, sau đó thử lại bằng `monkeypatch.chdir`.
3. Đặt hai `parametrize` chồng lên nhau, một cái có 3 giá trị, một cái có 2. Có mấy test?

Gợi ý bài 2: `monkeypatch.chdir(tmp_path)` làm cả hai việc trong một dòng. Bài 3: 6, mọi cặp kết hợp.

# Lỗi hay gặp

`misconceptions/test_shared.py`:

```python
import pytest


@pytest.fixture(scope="module")
def cart():
    return []


def test_add(cart):
    cart.append("trà")
    assert cart == ["trà"]


def test_starts_empty(cart):
    assert cart == []


@pytest.fixture
def user():
    return {"name": "Lan"}


def test_forgot_parameter():
    assert user["name"] == "Lan"
```

```
E       AssertionError: assert ['trà'] == []
E         
E         Left contains one more item: 'trà'
E         Use -v to get more diff
E       TypeError: 'FixtureFunctionDefinition' object is not subscriptable
FAILED misconceptions/test_shared.py::test_starts_empty - AssertionError: assert ['trà'] == []
FAILED misconceptions/test_shared.py::test_forgot_parameter - TypeError: 'FixtureFunctionDefiniti...
2 failed, 1 passed
```

1. **Scope rộng với dữ liệu bị sửa.** `test_starts_empty` hỏng vì `test_add` đã bỏ trà vào cùng một giỏ. Chạy riêng thì nó lại đạt.
2. **Quên ghi fixture làm tham số.** `user` trong test đó là chính **hàm** fixture, không phải dữ liệu.
3. **Gọi fixture như hàm: `store()`.** pytest báo lỗi. Fixture chỉ được xin qua tham số.
4. **Fixture làm quá nhiều việc.** Đọc test mà không biết dữ liệu từ đâu ra. Dữ liệu quan trọng cho kết quả nên nằm ngay trong test.
5. **Cho cả `if` vào test có `parametrize`.** Test có logic riêng thì ai kiểm tra nó? Tách thành hai test.

# Tóm tắt

- Fixture chuẩn bị, `yield` rồi dọn dẹp; xin bằng tên tham số.
- `conftest.py` để dùng chung, không cần `import`.
- `parametrize` biến một bảng dữ liệu thành nhiều test độc lập.
- `tmp_path`, `monkeypatch`, `capsys` có sẵn.
- Giữ `scope` mặc định, trừ khi thứ đó đắt và không bị sửa.

Bài tiếp theo: `042-logging`, để chương trình kể lại nó đã làm gì.
