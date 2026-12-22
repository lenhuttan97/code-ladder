---
title: "Cấu trúc project: code nằm đâu để người khác cài được?"
track: python/core
level: L3
prereqs:
  - tracks/python/core/L2-mid/045-pyproject-toml
  - tracks/python/core/L2-mid/048-poetry-vs-uv
status: verified
scene3d: null
sources:
  - https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/
  - https://packaging.python.org/en/latest/specifications/entry-points/
  - https://docs.astral.sh/uv/concepts/build-backend/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dựng project theo `src` layout, có test và lệnh chạy riêng.
2. Tách entry point khỏi luật nghiệp vụ và nói vì sao nên tách.
3. Giải thích vì sao code chạy trên máy mình mà hỏng trên máy khách.
4. Kiểm tra gói bằng cách cài vào một môi trường sạch.

# Giải thích

Bài 045 viết `pyproject.toml`, bài 048 khóa dependency. Bài này trả lời câu hỏi còn lại: từng file nên nằm ở đâu.

## Python tìm module theo thư mục đang đứng

Khi chạy `python -m ...` hoặc `python -c ...`, thư mục hiện tại nằm đầu danh sách tìm module. File nào nằm cạnh bạn cũng `import` được, kể cả khi nó
**không** thuộc gói. Máy khách không có những file đó.

## `src` layout

Đặt gói trong `src/` thì từ thư mục gốc không `import` thẳng được. Bạn buộc phải cài project, và nhờ vậy luôn chạy đúng thứ khách sẽ nhận:

```
shop/
├── pyproject.toml            metadata, dependency, lệnh chạy
├── sales.csv                 dữ liệu mẫu
├── src/shop_report/
│   ├── __init__.py
│   ├── cli.py                entry point: đọc tham số, đọc file, in kết quả
│   └── report.py             luật nghiệp vụ: chỉ tính toán
└── tests/test_report.py
```

Đặt gói ngay ở gốc gọi là **flat layout**. Cách này ít thư mục hơn và vẫn phổ biến, nhưng bạn phải tự nhớ kiểm tra bản đã cài.

## Entry point mỏng

**Entry point** là chỗ chương trình bắt đầu. Nó chỉ nên nối thế giới bên ngoài (tham số, file, màn hình) với hàm tính toán. Hàm tính toán không biết gì
về file, nên test không cần file.

# Ví dụ

Cần có `uv`. Chạy tất cả bằng `bash code/run.sh`; mỗi ví dụ tự tạo môi trường tạm rồi xóa.

## Ví dụ mẫu (I Do): báo cáo bán hàng

`shop/pyproject.toml`:

```toml
[project]
name = "shop-report"
version = "0.1.0"
description = "Print the total of a sales file"
requires-python = ">=3.12"
dependencies = []

[project.scripts]
shop-report = "shop_report.cli:main"

[build-system]
requires = ["uv_build>=0.13,<0.14"]
build-backend = "uv_build"
```

Dòng dưới `[project.scripts]` đọc là: lệnh `shop-report` gọi hàm `main` trong module `shop_report.cli`.

Luật nghiệp vụ, `shop/src/shop_report/report.py`:

```python
"""Business rules only: no files, no printing."""


def total_by_product(rows: list[dict[str, str]]) -> dict[str, int]:
    totals: dict[str, int] = {}
    for row in rows:
        amount = int(row["quantity"]) * int(row["price"])
        totals[row["product"]] = totals.get(row["product"], 0) + amount
    return totals
```

Entry point, `shop/src/shop_report/cli.py`:

```python
"""Entry point: read arguments and files, call the rules, print the result."""
import argparse
import csv

from shop_report.report import total_by_product


def main() -> None:
    parser = argparse.ArgumentParser(prog="shop-report")
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with open(args.csv_file, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    for product, total in sorted(total_by_product(rows).items()):
        print(f"{product}: {total}")
```

Test nằm ngoài gói, `shop/tests/test_report.py`:

```python
import unittest

from shop_report.report import total_by_product


class ReportTest(unittest.TestCase):
    def test_adds_rows_of_the_same_product(self):
        rows = [
            {"product": "pen", "quantity": "2", "price": "5"},
            {"product": "pen", "quantity": "1", "price": "5"},
        ]
        self.assertEqual(total_by_product(rows), {"pen": 15})

    def test_no_rows(self):
        self.assertEqual(total_by_product([]), {})
```

Cài và dùng như một người khách (`demo.sh`):

```bash
# Install the project into a throwaway environment, then use it like a customer would.
set -e
env="$(mktemp -d)"
trap 'rm -rf "$env"' EXIT
uv venv -q "$env"
VIRTUAL_ENV="$env" uv pip install -q --editable shop
"$env/bin/shop-report" shop/sales.csv
"$env/bin/python" -m unittest discover -s shop/tests 2>&1 | tail -1
```

```
book: 30
pen: 30
OK
```

`--editable` cài một đường dẫn trỏ về `src/`, nên sửa code là có hiệu lực ngay, không phải cài lại. Trước khi phát hành thì thử thêm một lần cài thường, không
có `--editable`.

## Cùng làm (We Do): lệnh đếm từ

Project `you_do/` có hàm `main` trong `src/word_count/cli.py`. Điền để gõ `word-count` là chạy:

```toml
[project.scripts]
____ = "____:____"
```

Gợi ý: vế trái là thứ người dùng gõ. Vế phải gồm module và hàm, cách nhau bằng dấu hai chấm. Đường dẫn module có chữ `src` không?

Đáp án (`you_do/pyproject.toml`):

```toml
[project]
name = "word-count"
version = "0.1.0"
requires-python = ">=3.12"

[project.scripts]
word-count = "word_count.cli:main"

[build-system]
requires = ["uv_build>=0.13,<0.14"]
build-backend = "uv_build"
```

`src` không xuất hiện: nó là thư mục chứa, không phải gói.

## Tự làm (You Do)

1. Tách một file `word_count.py` vừa đọc `sys.stdin` vừa đếm thành hai module, `cli.py` và `counter.py`.
2. Cho phép chạy thêm bằng `python -m word_count`. Cần file tên gì?
3. Viết test cho hàm đếm mà không đụng tới `stdin`.

Lời giải nằm trong `you_do/`. Bài 1 gồm `you_do/src/word_count/counter.py` và `you_do/src/word_count/cli.py`:

```python
import sys

from word_count.counter import count_words


def main() -> None:
    print(count_words(sys.stdin.read()))
```

Bài 2 là `you_do/src/word_count/__main__.py`:

```python
from word_count.cli import main

main()
```

Bài 3 là `you_do/tests/test_counter.py`. Chạy cả ba bằng `you_do.sh`:

```
3
2
OK
```

# Lỗi hay gặp

## 1. Chạy test khi chưa cài project

```bash
python3 -m unittest discover -s shop/tests 2>&1 | grep Error
exit 1
```

```
ImportError: Failed to import test module: test_report
ModuleNotFoundError: No module named 'shop_report'
```

Vì sao: gói nằm trong `src/`, không nằm cạnh bạn. Đây là điều ta muốn: nó nhắc bạn cài.

Sửa: `uv sync`, hoặc `uv pip install -e .` trong môi trường ảo. Đừng thêm `sys.path.append("src")` vào test, vì làm vậy là bỏ luôn lớp kiểm tra này.

## 2. Chạy ở máy mình, hỏng ở máy khách

Thư mục `flat/` có gói `shop_report` và một file `money.py` nằm **bên cạnh** gói. `misconception_flat_layout.sh` cài nó rồi thử ở hai nơi:

```
inside the project folder:
5 VND
on a customer machine:
ModuleNotFoundError: No module named 'money'
```

Vì sao: `money.py` không thuộc gói nên không được cài. Đứng trong thư mục project, Python tìm thấy nó nhờ thư mục hiện tại.

Sửa: đưa `money.py` vào trong gói và viết `from shop_report.money import with_unit`. Dùng `src` layout thì lỗi này lộ ngay lần test đầu.

## 3. Đặt tên gói và tên phân phối giống nhau một cách máy móc

`shop-report` là tên để **cài**, `shop_report` là tên để **import**. `import shop-report` là lỗi cú pháp, vì `-` là phép trừ.

# Tóm tắt

- Thư mục hiện tại luôn được tìm trước, nên file ngoài gói vẫn import được trên máy bạn.
- `src` layout buộc cài project, nhờ đó test đúng thứ sẽ phát hành.
- Entry point mỏng; luật nghiệp vụ không đọc file, không in.
- `[project.scripts]` tạo lệnh; `__main__.py` cho phép `python -m`.
- Thử cài vào môi trường sạch trước khi phát hành.

Bài tiếp theo: `052-type-checking-mypy`, để máy kiểm tra kiểu trên toàn project.
