---
title: "Pipeline dữ liệu: đọc, kiểm tra, ghi, chạy lại vẫn đúng"
track: python/core
level: L3
prereqs:
  - tracks/python/core/L2-mid/039-dataclasses
  - tracks/python/core/L2-mid/042-logging
  - tracks/python/core/L2-mid/043-sqlite3-from-python
  - tracks/python/core/L3-senior/052-type-checking-mypy
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/csv.html
  - https://sqlite.org/lang_upsert.html
  - https://docs.python.org/3/library/logging.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chia pipeline thành ba bước đọc, biến đổi, ghi, và test được từng bước.
2. Biến hàng chữ thành đối tượng có kiểu, và nêu lý do khi từ chối một hàng.
3. Viết bước ghi chạy lại nhiều lần vẫn cho một kết quả.
4. Đặt ngưỡng dừng khi dữ liệu xấu quá nhiều.

# Giải thích

Mỗi đêm cửa hàng gửi một file CSV, và ta cần đưa nó vào cơ sở dữ liệu. Chuỗi việc đó gọi là **pipeline**, thường chia ba bước **ETL**: extract (đọc), transform (biến đổi), load (ghi).

## Dữ liệu thật luôn bẩn

Ngày sai định dạng, số âm, khoảng trắng thừa, hàng lặp. Bài 052 đã cho thấy mypy không kiểm tra dữ liệu từ ngoài. Vì vậy ta đặt **một cửa kiểm tra** ở ranh giới: vào là chữ, ra là đối tượng đã đúng kiểu. Code phía sau không phải kiểm tra lại.

## Từ chối, nhưng không giấu

Với hàng sai có ba lựa chọn: dừng cả pipeline, lặng lẽ bỏ qua, hoặc **bỏ qua và ghi lại lý do**. Lựa chọn thứ ba giữ dữ liệu tốt chảy tiếp mà người sau vẫn sửa được phần hỏng.

Nhưng nếu 90% hàng sai thì có lẽ cả file sai định dạng. Lúc đó dừng lại là đúng.

## Chạy lại không đổi kết quả

Pipeline sẽ có lúc chạy lại: mạng đứt, ai đó bấm nhầm. Một thao tác **idempotent** cho cùng kết quả dù chạy một hay nhiều lần. Muốn vậy, bước ghi cần một khóa nhận diện hàng, ở đây là `order_id`.

# Ví dụ

## Ví dụ mẫu (I Do)

`sales.csv` có đủ loại rắc rối:

```
order_id,sold_on,product,quantity,price
1,2026-12-01,pen,2,5
2,2026-12-01,book,1,30
3,2026-12-02,pen,-4,5
4,12/02/2026,pen,1,5
2,2026-12-01,book,1,30
5,2026-12-03, Ruler ,3,8
```

`pipeline.py`:

```python
"""Extract sales from CSV, validate and clean them, then load them into SQLite."""
import csv
import logging
import sqlite3
from collections.abc import Iterable, Iterator
from dataclasses import astuple, dataclass
from datetime import date

log = logging.getLogger("pipeline")


@dataclass(frozen=True)
class Sale:
    order_id: int
    sold_on: str
    product: str
    quantity: int
    price: int


@dataclass(frozen=True)
class Rejected:
    line: int
    reason: str


def extract(path: str) -> Iterator[tuple[int, dict[str, str]]]:
    """Yield (line number, raw row), one row at a time."""
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            yield reader.line_num, row


def parse(row: dict[str, str]) -> Sale:
    """Turn text into typed values. Raise ValueError when the row cannot be trusted."""
    sale = Sale(
        order_id=int(row["order_id"]),
        sold_on=date.fromisoformat(row["sold_on"]).isoformat(),
        product=row["product"].strip().lower(),
        quantity=int(row["quantity"]),
        price=int(row["price"]),
    )
    if not sale.product:
        raise ValueError("product is empty")
    if sale.quantity <= 0 or sale.price < 0:
        raise ValueError(f"bad quantity or price: {sale.quantity}, {sale.price}")
    return sale


def transform(rows: Iterable[tuple[int, dict[str, str]]], rejected: list[Rejected]) -> Iterator[Sale]:
    for line, row in rows:
        try:
            yield parse(row)
        except (ValueError, TypeError, AttributeError) as error:
            rejected.append(Rejected(line, str(error)))
            log.warning("line %d rejected: %s", line, error)


def load(conn: sqlite3.Connection, sales: Iterable[Sale]) -> int:
    """Write everything in one transaction. Running it again changes nothing."""
    conn.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            order_id INTEGER PRIMARY KEY,
            sold_on TEXT NOT NULL,
            product TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price INTEGER NOT NULL
        )
    """)
    with conn:
        conn.executemany("""
            INSERT INTO sales VALUES (?, ?, ?, ?, ?)
            ON CONFLICT (order_id) DO UPDATE SET
                sold_on = excluded.sold_on, product = excluded.product,
                quantity = excluded.quantity, price = excluded.price
        """, (astuple(sale) for sale in sales))
    return int(conn.execute("SELECT COUNT(*) FROM sales").fetchone()[0])


def run(path: str, conn: sqlite3.Connection, max_rejected_share: float = 0.5) -> list[Rejected]:
    rejected: list[Rejected] = []
    sales = list(transform(extract(path), rejected))
    read = len(sales) + len(rejected)
    if read and len(rejected) / read > max_rejected_share:
        raise RuntimeError(f"{len(rejected)} of {read} rows rejected, nothing was loaded")
    stored = load(conn, sales)
    log.info("read %d, rejected %d, rows in table %d", read, len(rejected), stored)
    return rejected
```

`demo.py` chạy pipeline hai lần trên cùng một file:

```python
import logging
import sqlite3
import sys

from pipeline import run

logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(message)s")
conn = sqlite3.connect(":memory:")
for attempt in (1, 2):
    print("run", attempt)
    run("sales.csv", conn)
print(conn.execute("SELECT product, SUM(quantity * price) FROM sales GROUP BY product ORDER BY product").fetchall())
conn.close()
```

```
run 1
WARNING line 4 rejected: bad quantity or price: -4, 5
WARNING line 5 rejected: Invalid isoformat string: '12/02/2026'
INFO read 6, rejected 2, rows in table 3
run 2
WARNING line 4 rejected: bad quantity or price: -4, 5
WARNING line 5 rejected: Invalid isoformat string: '12/02/2026'
INFO read 6, rejected 2, rows in table 3
[('book', 30), ('pen', 10), ('ruler', 24)]
```

Những điểm cần chú ý:

- `extract` và `transform` là generator (bài 031), đọc từng hàng. `run` gom lại thành danh sách, vì cần biết tỷ lệ hỏng **trước khi** ghi.
- `parse` gom mọi luật vào một chỗ. ` Ruler ` thành `ruler`; `12/02/2026` bị từ chối thay vì đoán là tháng 12 hay ngày 12.
- `load` ghi tất cả trong một giao dịch. `ON CONFLICT ... DO UPDATE` thay hàng cũ có cùng `order_id`, nên lần chạy hai không thêm hàng nào.
- Log ghi **số dòng** và lý do, không ghi cả hàng, vì hàng thật có thể chứa dữ liệu cá nhân.
- `check_types.sh` chạy mypy ở chế độ chặt trên file này:

```
Success: no issues found in 2 source files
```

## Cùng làm (We Do): lưu lại hàng hỏng

Người bán cần một file để sửa. Điền chỗ trống:

```python
def write_rejected(path: str, rejected: Iterable[Rejected]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.____(file)
        writer.writerow(["line", "reason"])
        writer.____((item.____, item.____) for item in rejected)
```

Gợi ý: lý do có thể chứa dấu phẩy, như `bad quantity or price: -4, 5`. Tự nối chuỗi bằng `","` thì hỏng ở đâu?

Đáp án (`you_do.py`):

```python
def write_rejected(path: str, rejected: Iterable[Rejected]) -> None:
    """Exercise 1: keep the bad rows where a person can fix them."""
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["line", "reason"])
        writer.writerows((item.line, item.reason) for item in rejected)
```

Module `csv` tự thêm dấu nháy quanh giá trị có dấu phẩy.

## Tự làm (You Do)

1. `in_batches(items, size)`: chia dòng dữ liệu thành từng lô, để nạp file rất lớn mà không giữ hết trong bộ nhớ.
2. `new_files(conn, folder)`: tìm các file CSV chưa xử lý, theo một bảng `processed_files`.
3. Trong `run`, ghi tên file vào `processed_files`. Nên ghi trong **cùng** giao dịch với dữ liệu hay sau đó?

Lời giải bài 1 và 2, kiểm tra bằng `test_pipeline.py`:

```python
def in_batches[T](items: Iterable[T], size: int) -> Iterator[list[T]]:
    """Exercise 2: load a huge file without holding it in memory."""
    iterator = iter(items)
    while batch := list(itertools.islice(iterator, size)):
        yield batch


def new_files(conn: sqlite3.Connection, folder: Path) -> list[Path]:
    """Exercise 3: files that were not processed yet, oldest name first."""
    conn.execute("CREATE TABLE IF NOT EXISTS processed_files (name TEXT PRIMARY KEY)")
    done = {name for (name,) in conn.execute("SELECT name FROM processed_files")}
    return [path for path in sorted(folder.glob("*.csv")) if path.name not in done]
```

Lời giải bài 3: cùng giao dịch. Ghi riêng thì máy có thể tắt ở giữa, và ta không biết file đã nạp chưa. Nhờ bước ghi idempotent, chạy lại vẫn an toàn, chỉ tốn công.

# Lỗi hay gặp

## 1. Chỉ `INSERT`, rồi chạy lại

```python
import logging
import sqlite3

from pipeline import extract, transform

logging.disable()
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE sales (order_id INTEGER, total INTEGER)")
for _ in range(2):
    with conn:
        conn.executemany("INSERT INTO sales VALUES (?, ?)",
                         [(s.order_id, s.quantity * s.price) for s in transform(extract("sales.csv"), [])])
print("total after two runs:", conn.execute("SELECT SUM(total) FROM sales").fetchone()[0])
conn.close()
```

```
total after two runs: 188
```

Doanh thu đúng là 64. Hàng lặp trong file và lần chạy thứ hai đẩy nó lên 188.

Sửa: khóa chính cho định danh của nguồn, kèm `ON CONFLICT`.

## 2. `except Exception: pass`

```python
from pipeline import extract, parse

good = []
for _, row in extract("sales.csv"):
    try:
        good.append(parse(row))
    except Exception:
        pass
print("done,", len(good), "rows")
```

```
done, 4 rows
```

Vì sao nguy hiểm: báo cáo thiếu hai đơn mà log sạch bong. Sai tên cột sau một lần đổi file cũng bị nuốt, và mọi hàng biến mất.

Sửa: bắt đúng loại lỗi, ghi số dòng và lý do, đếm số bị loại, đặt ngưỡng dừng.

## 3. Đoán thay cho dữ liệu mơ hồ

`02/12/2026` là ngày 2 tháng 12 hay ngày 12 tháng 2? Đoán sai thì không ai phát hiện, vì cả hai đều là ngày hợp lệ.

Sửa: thống nhất định dạng `YYYY-MM-DD` với bên gửi và từ chối phần còn lại.

# Tóm tắt

- Ba bước riêng: đọc, biến đổi, ghi. Mỗi bước test được một mình.
- Kiểm tra ở ranh giới, phía sau chỉ làm việc với đối tượng có kiểu.
- Hàng hỏng bị loại kèm số dòng và lý do; hỏng quá nhiều thì dừng.
- Ghi theo khóa trong một giao dịch, để chạy lại không nhân đôi dữ liệu.
- Không đoán dữ liệu mơ hồ.

Bài tiếp theo: `059-cpython-bytecode`, mở đầu phần chuyên sâu.
