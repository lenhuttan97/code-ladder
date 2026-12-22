---
title: "Mini-project: đọc file log lớn bằng dây chuyền generator"
track: python/core
level: L2
prereqs:
  - tracks/python/core/L2-mid/030-comprehensions
  - tracks/python/core/L2-mid/031-iterators-generators
  - tracks/python/core/L2-mid/032-decorators
  - tracks/python/core/L2-mid/033-context-managers
  - tracks/python/core/L2-mid/034-dunder-and-overloading
  - tracks/python/core/L2-mid/035-enums
  - tracks/python/core/L2-mid/036-regex
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/howto/functional.html
  - https://docs.python.org/3/library/tracemalloc.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chia một bài xử lý dữ liệu thành các bước đọc, phân tích, tổng hợp.
2. Nối các bước bằng generator để bộ nhớ không tăng theo kích thước file.
3. Xử lý dòng hỏng mà không dừng chương trình và không giấu chúng đi.
4. Viết test cho từng bước mà không cần file thật.

# Giải thích

Dự án này ghép generator (031), context manager (033) và regex (036). Đầu vào là log truy cập:

```text
2026-03-01T09:30:00 POST /api/pay 503 840ms
```

Yêu cầu: đếm số dòng, số lỗi 5xx theo từng giờ, và yêu cầu chậm nhất. File có thể lớn hơn RAM, và có vài dòng hỏng.

## Dây chuyền

```text
file ──> read_lines ──> parse ──> summarise ──> Report
         từng dòng      dict      cộng dồn
```

Mỗi trạm chỉ nhận **một** phần tử, xử lý, rồi chuyển đi. Không trạm nào giữ cả file. Trạm cuối kéo dữ liệu: `summarise` hỏi `parse`, `parse` hỏi `read_lines`, và chỉ khi đó một dòng mới được đọc.

Chia như vậy còn có lợi khi test: `parse` nhận **bất kỳ** iterable nào, nên test chỉ cần một danh sách chuỗi.

## Dòng hỏng

Có ba cách xử lý một dòng sai dạng:

| Cách | Hậu quả |
|---|---|
| ném lỗi và dừng | một dòng hỏng trong mười triệu dòng làm mất cả báo cáo |
| bỏ qua, không nói gì | báo cáo sai mà không ai biết |
| bỏ qua **và đếm** | có báo cáo, và biết nó đáng tin tới đâu |

Ta chọn cách thứ ba.

# Ví dụ

## Ví dụ mẫu (I Do): `log_report.py`

```python
# module used by demo.py and the tests
"""Summarise a large access log without loading it into memory."""
import re
from collections import Counter
from dataclasses import dataclass, field

LINE = re.compile(
    r"""
    (?P<date>\d{4}-\d{2}-\d{2})T(?P<hour>\d{2}):\d{2}:\d{2}
    \s(?P<method>[A-Z]+)
    \s(?P<path>\S+)
    \s(?P<status>\d{3})
    \s(?P<ms>\d+)ms
    """,
    re.VERBOSE,
)


@dataclass
class Report:
    total: int = 0
    skipped: int = 0
    errors_by_hour: Counter = field(default_factory=Counter)
    slowest: tuple[int, str] = (0, "")


def read_lines(path):
    with open(path, encoding="utf-8", errors="replace") as file:
        for line in file:
            yield line.rstrip("\n")


def parse(lines):
    """Yield a dict for each valid line and None for each bad one."""
    for line in lines:
        match = LINE.fullmatch(line)
        if match is None:
            yield None
            continue
        entry = match.groupdict()
        yield {**entry, "status": int(entry["status"]), "ms": int(entry["ms"])}


def summarise(entries):
    report = Report()
    for entry in entries:
        if entry is None:
            report.skipped += 1
            continue
        report.total += 1
        if entry["status"] >= 500:
            report.errors_by_hour[entry["hour"]] += 1
        report.slowest = max(report.slowest, (entry["ms"], entry["path"]))
    return report


def build_report(path):
    return summarise(parse(read_lines(path)))
```

Lý do của từng quyết định:

- `read_lines` là generator có `with` bên trong, nên file mở trong suốt thời gian đọc và tự đóng khi đọc xong.
- `errors="replace"` thay byte không phải UTF-8 bằng ký tự `�`. Một byte lạ không đáng để dừng cả chương trình.
- `parse` trả ra `None` cho dòng hỏng, để `summarise` là nơi **duy nhất** đếm.
- `Counter` chỉ lớn theo số giờ, không theo số dòng.
- `@dataclass` tự viết `__init__` cho `Report`; bài 039 dạy kỹ. `default_factory` tạo một `Counter` mới cho mỗi báo cáo.
- `slowest` là tuple `(ms, path)`: `max` so `ms` trước.

Chạy trên 50 000 dòng sinh bởi `make_log.py`, đo bộ nhớ bằng `tracemalloc` (`demo.py`):

```python
import os
import tempfile
import tracemalloc

from log_report import build_report
from make_log import write_log

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "access.log")
    write_log(path, 50_000)
    size = os.path.getsize(path)

    tracemalloc.start()
    report = build_report(path)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()

print("lines:", report.total, "| skipped:", report.skipped)
print("errors by hour:", report.errors_by_hour.most_common())
print("slowest:", report.slowest)
print("file over 2 MB:", size > 2_000_000, "| peak memory under 0.5 MB:", peak < 500_000)
```

```
lines: 49950 | skipped: 50
errors by hour: [('20', 881), ('14', 406), ('09', 173)]
slowest: (900, '/cart')
file over 2 MB: True | peak memory under 0.5 MB: True
```

File hơn 2 MB nhưng đỉnh bộ nhớ chưa tới 0,5 MB. Với file 10 GB, con số này gần như không đổi.

## Cùng làm (We Do): lấy N đường dẫn được gọi nhiều nhất

Viết bước tổng hợp khác, dùng lại `parse`:

```python
def top_paths(entries, count=3):
    return Counter(____ for entry in entries if ____).____(count)
```

Gợi ý: `entries` có thể chứa `None`. Dùng ngoặc vuông hay ngoặc tròn để không tạo danh sách trung gian?

Đáp án nằm trong `you_do.py` ở phần dưới. `Counter(...)` nhận thẳng generator expression.

## Tự làm (You Do)

1. `only_errors(entries)`: một trạm **lọc**, chỉ cho qua mã từ 400 trở lên. Nó phải lười, tức là trả về generator.
2. `read_any(path)`: đọc cả file `.gz`. Các trạm sau phải dùng được mà không sửa gì.
3. Thêm lỗi theo **đường dẫn** vào `Report`. Phải sửa những hàm nào? Vì sao `parse` không nằm trong số đó?

```python
"""Solutions for the exercises."""
import gzip
from collections import Counter

from log_report import read_lines


def top_paths(entries, count=3):
    return Counter(entry["path"] for entry in entries if entry).most_common(count)


def only_errors(entries):
    return (entry for entry in entries if entry and entry["status"] >= 400)


def read_any(path):
    """Read .gz files line by line too."""
    if not str(path).endswith(".gz"):
        yield from read_lines(path)
        return
    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as file:
        for line in file:
            yield line.rstrip("\n")
```

Test cho cả dự án (`test_log_report.py`):

```python
import gzip
import os
import tempfile
import unittest

from log_report import build_report, parse, summarise
from you_do import only_errors, read_any, top_paths

GOOD = [
    "2026-03-01T09:00:00 GET /cart 200 12ms",
    "2026-03-01T09:30:00 POST /api/pay 503 840ms",
    "2026-03-01T14:00:00 GET /cart 404 3ms",
]


class LogReportTest(unittest.TestCase):
    def test_summary(self):
        report = summarise(parse([*GOOD, "garbage", ""]))
        self.assertEqual((report.total, report.skipped), (3, 2))
        self.assertEqual(report.errors_by_hour, {"09": 1})
        self.assertEqual(report.slowest, (840, "/api/pay"))

    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "empty.log")
            open(path, "w").close()
            self.assertEqual(build_report(path).total, 0)

    def test_pipeline_is_lazy(self):
        def lines():
            yield GOOD[0]
            raise AssertionError("read too far")

        self.assertEqual(next(parse(lines()))["path"], "/cart")

    def test_exercises(self):
        self.assertEqual(top_paths(parse([*GOOD, "bad"]), 1), [("/cart", 2)])
        self.assertEqual([e["status"] for e in only_errors(parse(GOOD))], [503, 404])
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "a.log.gz")
            with gzip.open(path, "wt", encoding="utf-8") as file:
                file.write("\n".join(GOOD))
            self.assertEqual(list(read_any(path)), GOOD)


if __name__ == "__main__":
    unittest.main()
```

`test_pipeline_is_lazy` đáng chú ý: nguồn dữ liệu ném lỗi nếu bị đọc quá dòng đầu. Nếu ai đó đổi `parse` thành trả về danh sách, test này báo ngay.

# Lỗi hay gặp

```python
import os
import tempfile
import tracemalloc

from log_report import parse
from make_log import write_log

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "access.log")
    write_log(path, 20_000)
    tracemalloc.start()
    with open(path, encoding="utf-8") as file:
        lines = file.readlines()
    print("readlines uses more than the file size:", tracemalloc.get_traced_memory()[1] > os.path.getsize(path))
    tracemalloc.stop()

    with open(path, encoding="utf-8") as file:
        entries = parse(line.rstrip("\n") for line in file)
    try:
        next(entries)
    except ValueError as error:
        print("ValueError:", error)
```

Kết quả của `misconceptions.py`:

```
readlines uses more than the file size: True
ValueError: I/O operation on closed file.
```

1. **`readlines()` ở đầu dây chuyền.** Nó nạp cả file, còn tốn hơn kích thước file vì mỗi dòng là một đối tượng. Một trạm làm vậy là mất hết lợi ích của các trạm khác. `list(...)` và
   `sorted(...)` giữa dây chuyền cũng thế.
2. **Đóng file trước khi dùng generator.** Generator chưa đọc gì khi khối `with` kết thúc. Đặt `with` bên trong hàm generator, như `read_lines`.
3. **`except Exception: pass` cho dòng hỏng.** Nó nuốt cả lỗi trong code của bạn. Chỉ xử lý đúng trường hợp `match is None`, và đếm.

# Tóm tắt

- Chia thành trạm nhỏ, mỗi trạm nhận iterable và trả ra từng phần tử.
- Bộ nhớ phụ thuộc vào kết quả tổng hợp, không phụ thuộc kích thước file.
- Dòng hỏng thì bỏ qua và đếm, đừng im lặng.
- Trạm nhận iterable bất kỳ nên test không cần file.

Bài tiếp theo: `038-type-hints`, ghi rõ hàm nhận gì và trả về gì.
