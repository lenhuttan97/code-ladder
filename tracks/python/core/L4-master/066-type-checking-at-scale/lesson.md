---
title: ""Type checking quy mô lớn: siết dần, không chặn ai""
track: python/core
level: L4
prereqs:
  - tracks/python/core/L3-senior/052-type-checking-mypy
status: verified
scene3d: null
sources:
  - https://mypy.readthedocs.io/en/stable/existing_code.html
  - https://mypy.readthedocs.io/en/stable/config_file.html
  - https://mypy.readthedocs.io/en/stable/type_inference_and_annotations.html  # --check-untyped-defs
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao mypy im lặng với code chưa có type hint.
2. Viết cấu hình mypy có ba nhóm module: đã siết, bình thường, đang nợ.
3. Chặn lỗi kiểu mới mà không bắt sửa hết lỗi cũ.
4. Chọn thứ tự module để thêm kiểu.

# Giải thích

Bài 052 bật mypy cho một project mới. Codebase cũ 100 000 dòng thì khác: chạy lần đầu ra 3000 lỗi, CI đỏ, và cả đội tắt mypy sau một tuần.

## Mypy bỏ qua hàm chưa có kiểu

Mặc định, thân của một hàm không có type hint nào sẽ **không** được kiểm tra. "Success: no issues found" có thể chỉ có nghĩa là chưa ai viết kiểu. Tùy chọn `check_untyped_defs` bắt mypy xem cả những hàm đó.

## Bánh cóc

Bánh cóc là cơ cấu chỉ quay một chiều. Áp dụng vào đây: số lỗi được phép giảm, không được phép tăng. Code mới phải sạch; nợ cũ trả dần. CI luôn xanh nên không ai có lý do tắt nó.

## Ba nhóm module

1. **Đã siết**: mọi hàm phải có kiểu. Danh sách này chỉ thêm.
2. **Bình thường**: luật mặc định.
3. **Đang nợ**: `ignore_errors = true`. Danh sách này chỉ bớt.

# Ví dụ

Code trong `shop/` là một package nhỏ mô phỏng codebase cũ. `run.sh` tải mypy 2.5.0 bằng `uvx`, không cài vào máy.

## Ví dụ mẫu (I Do): CI xanh từ ngày đầu

Bật mọi luật cùng lúc bằng `mypy --strict shop`:

```
shop/orders.py:16: error: Function is missing a type annotation  [no-untyped-def]
shop/legacy_report.py:5: error: Unsupported operand types for + ("str" and "int")  [operator]
shop/legacy_report.py:5: error: Unsupported operand types for + ("str" and "None")  [operator]
shop/legacy_report.py:5: note: Right operand is of type "int | None"
Found 3 errors in 2 files (checked 4 source files)
```

Ba lỗi trên bốn file. Trong codebase thật, con số này là hàng nghìn. Cấu hình có ba nhóm (`pyproject.toml`):

```toml
[project]
name = "shop"
version = "0.1.0"
requires-python = ">=3.12"

[tool.mypy]
python_version = "3.12"
files = ["shop"]
warn_unused_ignores = true
warn_redundant_casts = true

# Finished modules: every rule is on. Only ever add names here.
[[tool.mypy.overrides]]
module = ["shop.money"]
disallow_untyped_defs = true
disallow_any_generics = true

# Old modules with known errors. Only ever remove names here.
[[tool.mypy.overrides]]
module = ["shop.legacy_report"]
ignore_errors = true
```

Chạy `mypy` với cấu hình đó:

```
Success: no issues found in 4 source files
```

Lý do của từng phần:

1. `shop.money` là module nền, ít phụ thuộc, nhiều nơi dùng. Siết nó trước thì mọi nơi gọi đều được kiểm tra tốt hơn.
2. `shop.legacy_report` có hai lỗi thật. Ghi tên nó ra đây nghĩa là món nợ nhìn thấy được, thay vì nằm trong đầu ai đó.
3. `warn_unused_ignores` báo khi một `# type: ignore` không còn cần, để dọn đi.

Lỗi trong `legacy_report.py` đáng xem kỹ:

`shop/legacy_report.py`:

```python
from shop.orders import find_discount


def describe(code: str) -> str:
    return "discount " + find_discount(code)
```

`find_discount` trả về `int | None`. Cộng chuỗi với số thì luôn hỏng. Hàm này chưa ai gọi, hoặc chưa ai nói cho bạn biết nó hỏng. Đó là lý do đáng trả nợ.

## Mypy im lặng không có nghĩa là đúng

`examples/untyped_function.py` có hai hàm cùng một lỗi:

```python
from shop.orders import find_discount


def untyped(code):
    return 100 - find_discount(code)


def typed(code: str) -> int:
    return 100 - find_discount(code)
```

`mypy examples/untyped_function.py`:

```
examples/untyped_function.py:9: error: Unsupported operand types for - ("int" and "None")  [operator]
examples/untyped_function.py:9: note: Right operand is of type "int | None"
Found 1 error in 1 file (checked 1 source file)
```

Chỉ báo dòng 9. Thêm `--check-untyped-defs`:

```
examples/untyped_function.py:5: error: Unsupported operand types for - ("int" and "None")  [operator]
examples/untyped_function.py:5: note: Right operand is of type "int | None"
examples/untyped_function.py:9: error: Unsupported operand types for - ("int" and "None")  [operator]
examples/untyped_function.py:9: note: Right operand is of type "int | None"
Found 2 errors in 1 file (checked 1 source file)
```

Giờ cả hai. Tùy chọn này nên bật sớm: nó tìm lỗi trong code cũ mà chưa đòi ai viết thêm kiểu.

## Cùng làm (We Do): siết thêm một module

`shop/orders.py` còn một hàm chưa có kiểu:

```python
def print_total(prices, code):
    print(total(prices, code).amount)
```

1. Thêm kiểu cho hàm: `def print_total(prices: ____, code: ____) -> ____:`
2. Sửa cấu hình: `module = ["shop.money", ____]`
3. Từ giờ, ai thêm một hàm không kiểu vào `orders.py` thì chuyện gì xảy ra?

Đáp án: `list[Money]`, `str`, `None`; `"shop.orders"`; CI báo lỗi `no-untyped-def` ngay ở pull request đó. Mỗi pull request nhỏ như thế này đẩy bánh cóc thêm một nấc.

## Khi muốn giữ mức chi tiết hơn module

Một module có 40 lỗi, sửa một lần không xong. `ratchet.py` so số lỗi mỗi file với mốc đã lưu:

```python
"""Fail when a commit adds type errors to a module, and say when the baseline can shrink."""
import re
import sys
from collections import Counter

LINE = re.compile(r"^(?P<file>[^:]+):\d+: error: ")


def count_errors(mypy_output):
    return Counter(match["file"] for line in mypy_output.splitlines() if (match := LINE.match(line)))


def compare(baseline, current):
    """Return (problems, improvements) as lists of messages."""
    problems, improvements = [], []
    for file in sorted(baseline.keys() | current.keys()):
        before, now = baseline.get(file, 0), current.get(file, 0)
        if now > before:
            problems.append(f"{file}: {before} -> {now}")
        elif now < before:
            improvements.append(f"{file}: {before} -> {now}")
    return problems, improvements


if __name__ == "__main__":
    old = "shop/a.py:1: error: x\nshop/a.py:9: error: y\nshop/b.py:3: error: z"
    new = "shop/a.py:1: error: x\nshop/c.py:2: error: w\nshop/c.py:2: note: help"
    problems, improvements = compare(count_errors(old), count_errors(new))
    print("worse: ", problems)
    print("better:", improvements)
    sys.exit(0)
```

```
worse:  ['shop/c.py: 0 -> 1']
better: ['shop/a.py: 2 -> 1', 'shop/b.py: 1 -> 0']
```

CI chạy mypy, đếm, so với file mốc trong repo. Tăng thì đỏ. Giảm thì nhắc cập nhật mốc.

## Tự làm (You Do)

1. Sửa hai lỗi trong `legacy_report.py`, gồm trường hợp mã giảm giá không tồn tại. Xóa nó khỏi nhóm đang nợ, chạy lại `mypy`.
2. Lấy một project của bạn, chạy `mypy --strict` và đếm lỗi theo module. Xếp ba module nên làm đầu tiên, kèm lý do.
3. Viết cấu hình ba nhóm cho project đó sao cho lần chạy đầu tiên xanh.

Gợi ý bài 1:

```python
def describe(code: str) -> str:
    discount = find_discount(code)
    return "no discount" if discount is None else f"discount {discount}%"
```

Gợi ý bài 2: ưu tiên module được nhiều nơi import và ít import nơi khác, rồi tới module hay gây sự cố.

# Lỗi hay gặp

## 1. Rải `Any` và `# type: ignore` cho hết lỗi

`def total(prices: Any) -> Any` tắt kiểm tra ở mọi nơi dùng kết quả. Số lỗi về 0 mà không bắt thêm được lỗi nào. Sửa: ghi rõ mã lỗi `# type: ignore[operator]` kèm lý do, và để module trong nhóm đang nợ thay vì giả vờ đã xong.

## 2. Một pull request thêm kiểu cho 200 file

Không ai review nổi, và nó xung đột với mọi nhánh đang mở. Sửa: từng module một, kèm công việc đang làm ở đó.

## 3. Đổi hành vi trong lúc thêm kiểu

Thấy `None` có thể xảy ra liền thêm `if x is None: return 0`. Chương trình giờ âm thầm trả 0 ở chỗ trước đây báo lỗi. Sửa: thêm kiểu và sửa lỗi ở hai commit khác nhau, commit sau có test.

## 4. Không ghim phiên bản mypy

Bản mypy mới có thể tìm ra lỗi mới, và CI đỏ dù không ai sửa code. Sửa: ghim phiên bản trong nhóm dependency của dev, nâng cấp bằng một pull request riêng.

# Tóm tắt

- Mypy mặc định bỏ qua hàm chưa có kiểu; bật `check_untyped_defs` sớm.
- Ba nhóm module: đã siết chỉ thêm, đang nợ chỉ bớt.
- Bánh cóc giữ CI xanh và chặn lỗi mới.
- Bắt đầu từ module nền được nhiều nơi dùng.
- Thêm kiểu không được lẫn với đổi hành vi.

Bài tiếp theo: `067-packaging-strategy`, chọn công cụ quản lý gói cho cả đội.
