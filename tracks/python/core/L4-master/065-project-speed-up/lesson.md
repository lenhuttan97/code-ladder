---
title: ""Mini-project: làm nhanh pipeline dữ liệu""
track: python/core
level: L4
prereqs:
  - tracks/python/core/L3-senior/058-data-pipeline
  - tracks/python/core/L4-master/063-profiling-tools
  - tracks/python/core/L4-master/064-profiling-case-study
status: verified
scene3d: null
sources:
  - https://docs.python.org/3/library/profile.html
  - https://docs.python.org/3/library/sqlite3.html#sqlite3-controlling-transactions
  - https://docs.python.org/3/library/itertools.html#itertools.batched
  - https://sqlite.org/faq.html#q19  # why one commit per insert is slow
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Áp dụng quy trình của bài 064 cho chương trình có cả tính toán lẫn ghi đĩa.
2. Chỉ ra ba chỗ chậm hay gặp ở pipeline: commit từng dòng, truy vấn trong vòng lặp, phân tích ngày.
3. Viết bản nhanh nạp theo lô, vẫn đếm đúng dòng bị loại.
4. Nói rõ điều gì đã thay đổi về hành vi khi có lỗi giữa chừng.

# Giải thích

Bài 058 dựng một pipeline: đọc CSV, làm sạch, ghi vào SQLite. Dự án này nhận một pipeline cùng kiểu, chạy đúng nhưng chậm, và làm nó nhanh lên có bằng chứng.

## Yêu cầu

- Đầu vào: CSV bán hàng gồm `sold_at, shop, product, amount`. Một số dòng có `amount` hỏng.
- Đầu ra: bảng `sales` theo tháng, bảng `products` không trùng tên.
- Trả về `(số dòng đã nạp, số dòng bị loại)`.
- Mục tiêu: nhanh ít nhất gấp 5 với 5000 dòng, báo cáo tổng hợp giống hệt bản cũ.

## Pipeline chậm ở đâu là thường?

1. **Commit từng dòng**: mỗi lần commit, cơ sở dữ liệu phải bảo đảm dữ liệu nằm trên đĩa. 5000 dòng là 5000 lần chờ.
2. **Truy vấn trong vòng lặp**: tra mã sản phẩm cho từng dòng, dù chỉ có 300 sản phẩm.
3. **Phân tích ngày bằng `strptime`**: hàm này hiểu mọi định dạng nên chậm hơn hàm chỉ hiểu một định dạng.

Đó là phỏng đoán có cơ sở. Profile mới là bằng chứng.

# Ví dụ

## Ví dụ mẫu (I Do): từ profile tới bản nhanh

Bản cũ (`slow_pipeline.py`):

```python
def product_id(conn, name):
    row = conn.execute("SELECT id FROM products WHERE name = ?", (name,)).fetchone()
    if row:
        return row[0]
    return conn.execute("INSERT INTO products (name) VALUES (?)", (name,)).lastrowid


def load(csv_path, db_path):
    """Return (rows loaded, rows rejected)."""
    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA)
    loaded = rejected = 0
    with open(csv_path, encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                amount = int(row["amount"])
            except ValueError:
                rejected += 1
                continue
            month = datetime.strptime(row["sold_at"], "%Y-%m-%d %H:%M:%S").strftime("%Y-%m")
            conn.execute("INSERT INTO sales VALUES (?, ?, ?, ?)",
                         (month, row["shop"], product_id(conn, row["product"]), amount))
            conn.commit()
            loaded += 1
    conn.close()
    return loaded, rejected
```

**Bước 1, profile** (`profile_slow.py`, 5000 dòng):

```
   ncalls  tottime  cumtime  filename:lineno(function)
    10280    0.114    0.114  {method 'execute' of 'sqlite3.Connection' objects}
     4990    0.069    0.069  {method 'commit' of 'sqlite3.Connection' objects}
     4990    0.041    0.077  _strptime.py:516(_strptime)
        1    0.015    0.338  slow_pipeline.py:19(load)
```

Đọc bằng số lần gọi: 4990 dòng mà có 10 280 lần `execute`, tức hơn hai lần mỗi dòng. Một lần để chèn, một lần để tra sản phẩm. Cả ba phỏng đoán đều hiện diện.

**Bước 2, sửa**. Từng thay đổi và lý do:

`fast_pipeline.py`:

```python
# module: the same result with one transaction, a product cache and batched inserts.
import csv
import sqlite3
from datetime import datetime
from itertools import batched

from slow_pipeline import SCHEMA


class Loader:
    def __init__(self, conn):
        self._conn, self._products = conn, {}
        self.rejected = 0

    def product_id(self, name):
        if name not in self._products:
            cursor = self._conn.execute("INSERT INTO products (name) VALUES (?)", (name,))
            self._products[name] = cursor.lastrowid
        return self._products[name]

    def clean(self, rows):
        for sold_at, shop, product, amount in rows:
            try:
                amount = int(amount)
            except ValueError:
                self.rejected += 1
                continue
            month = f"{datetime.fromisoformat(sold_at):%Y-%m}"
            yield month, shop, self.product_id(product), amount


def load(csv_path, db_path, batch_size=5000):
    """Return (rows loaded, rows rejected). All rows are saved, or none."""
    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA)
    loader, loaded = Loader(conn), 0
    try:
        with conn, open(csv_path, encoding="utf-8", newline="") as file:
            rows = csv.reader(file)
            next(rows)
            for batch in batched(loader.clean(rows), batch_size):
                conn.executemany("INSERT INTO sales VALUES (?, ?, ?, ?)", batch)
                loaded += len(batch)
    finally:
        conn.close()
    return loaded, loader.rejected
```

1. `with conn` gói mọi thứ trong **một** giao dịch.
2. `_products` nhớ mã sản phẩm đã gặp. Bảng rỗng lúc bắt đầu nên không cần đọc trước.
3. `executemany` với từng lô 5000 dòng. `clean` là generator, nên bộ nhớ không phình theo kích thước file.
4. `fromisoformat` thay `strptime`.
5. `csv.reader` thay `DictReader`, bỏ việc tạo dict cho mỗi dòng.

**Bước 3, đo** (`measure.py`, một lần chạy trên ổ SSD):

```
slow: (4990, 10) in 0.25 s
fast: (4990, 10) in 0.02 s
```

Nhanh hơn khoảng 12 lần. Trên ổ đĩa quay, khoảng cách còn lớn hơn vì mỗi lần commit phải chờ đĩa.

**Bước 4, kiểm tra kết quả giống nhau**:

`checklist.py`:

```python
import tempfile
from pathlib import Path

import fast_pipeline
import slow_pipeline
from sales_data import write_sales

with tempfile.TemporaryDirectory() as folder:
    source = Path(folder) / "sales.csv"
    write_sales(source, 1_000)
    slow = slow_pipeline.load(source, Path(folder) / "slow.db")
    fast = fast_pipeline.load(source, Path(folder) / "fast.db")
print("rows loaded, rejected:", slow, "same:", slow == fast)
```

```
rows loaded, rejected: (998, 2) same: True
```

`test_pipeline.py` đi xa hơn: so báo cáo theo tháng, cửa hàng, sản phẩm của hai cơ sở dữ liệu.

## Hành vi khi lỗi đã đổi

Bản cũ commit từng dòng, nên gặp ngày hỏng ở dòng 3000 thì 2999 dòng trước vẫn nằm lại. Bản mới chỉ có hai kết quả: nạp hết hoặc không nạp gì. Với việc chạy lại được, cách mới dễ sống hơn: sửa file rồi chạy lại, không sợ trùng. Nhưng đây là **thay đổi hành vi**, phải nói trong mô tả pull request và có test:

```python
    def test_a_broken_date_leaves_nothing_behind(self):
        self.source.write_text("sold_at,shop,product,amount\n2026-01-01 10:00:00,a,tea,1\nyesterday,a,tea,2\n")
        with self.assertRaises(ValueError):
            fast_pipeline.load(self.source, self.folder / "fast.db", batch_size=1)
        self.assertEqual(self.query("fast.db", "SELECT COUNT(*) FROM sales"), [(0,)])
```

## Cùng làm (We Do): đo từng thay đổi riêng

Báo cáo tốt cho biết mỗi thay đổi đóng góp bao nhiêu. Chép `slow_pipeline.py`, sửa từng thứ một, đo ba lần, lấy số nhỏ nhất:

| Thay đổi thêm vào | Dự đoán (ms) | Đo được (ms) |
|---|---|---|
| Bản gốc | — | ____ |
| Một giao dịch | ____ | ____ |
| Nhớ mã sản phẩm | ____ | ____ |
| `executemany` | ____ | ____ |
| `fromisoformat` | ____ | ____ |

Gợi ý cho cột dự đoán: từ profile, bỏ hẳn `commit` thì tiết kiệm tối đa bao nhiêu? Dùng công thức Amdahl ở bài 064.

Lưu ý khi đọc kết quả: `cProfile` chỉ tính thời gian trong lời gọi `commit`. Mở giao dịch mới ở lần `execute` kế tiếp cũng tốn, nên bỏ commit từng dòng thường được lợi nhiều hơn con số 0,069 giây.

## Tự làm (You Do)

1. Điền xong bảng trên và viết một đoạn kết luận ba câu.
2. Tăng lên 500 000 dòng. Đo cả bộ nhớ bằng `tracemalloc`. Đổi `batch_size` thành 100 và 100 000, xem thời gian lẫn bộ nhớ.
3. Thêm yêu cầu mới: nạp hai lần cùng một file không được nhân đôi dữ liệu. Gợi ý: cần gì để nhận ra một dòng đã nạp? Viết test trước.
4. Viết báo cáo nửa trang: mục tiêu, profile, thay đổi, số đo, điều đã đổi về hành vi.

Tiêu chí tự chấm: test cũ vẫn qua; có số trước và sau kèm kích thước dữ liệu; thay đổi hành vi được nêu; không còn truy vấn nào nằm trong vòng lặp theo dòng.

# Lỗi hay gặp

## 1. Nhanh lên nhưng nuốt lỗi

Bọc cả vòng lặp trong `try/except Exception: pass` làm pipeline "chạy êm" và mất dữ liệu không ai biết. Sửa: chỉ bắt lỗi bạn hiểu (`ValueError` của `amount`), đếm số dòng bị loại, để các lỗi khác dừng chương trình.

## 2. Đọc hết file vào một list để `executemany`

`executemany(sql, list(rows))` với file 10 GB làm đầy bộ nhớ. Sửa: đưa generator hoặc từng lô.

## 3. Tắt an toàn của cơ sở dữ liệu để thắng benchmark

`PRAGMA synchronous = OFF` làm commit từng dòng nhanh hẳn. Đổi lại, mất điện có thể làm hỏng file. Sửa: gộp giao dịch cho lợi ích tương tự mà không mất an toàn.

## 4. Chuyển sang đa tiến trình ngay

SQLite chỉ cho một người ghi tại một thời điểm, nên bốn tiến trình cùng ghi sẽ xếp hàng. Sửa: tối ưu một tiến trình trước. Nếu phần làm sạch quá nặng, cho nhiều tiến trình làm sạch và một tiến trình ghi.

# Tóm tắt

- Số lần gọi trong profile chỉ thẳng tới truy vấn trong vòng lặp.
- Một giao dịch, nhớ kết quả tra cứu, ghi theo lô: ba sửa đổi có ích cho hầu hết pipeline.
- Generator giữ bộ nhớ ổn định.
- Gộp giao dịch đổi hành vi khi lỗi: phải có test và phải nói ra.

Bài tiếp theo: `066-type-checking-at-scale`, đưa kiểm tra kiểu vào một codebase cũ.
