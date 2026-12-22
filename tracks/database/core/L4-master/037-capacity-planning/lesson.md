---
title: ""Ước lượng dung lượng: năm phép nhân trước khi mua máy""
track: database/core
level: L4
prereqs:
  - tracks/database/core/L4-master/036-choosing-a-db
status: verified
scene3d: null
sources:
  - https://www.postgresql.org/docs/current/storage.html
  - https://sqlite.org/fileformat2.html  # page and cell layout
  - https://www.postgresql.org/docs/current/storage-page-layout.html  # 23-byte row header, 8 KB pages
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đổi "số đơn mỗi ngày" thành số lần ghi mỗi giây lúc cao điểm.
2. Ước lượng dung lượng bảng, index, bản sao và bản sao lưu.
3. Tính số kết nối bận cùng lúc bằng định luật Little.
4. Kiểm tra ước lượng bằng dữ liệu mẫu và nói sai số nằm ở đâu.

# Giải thích

Bài 036 yêu cầu ghi ngưỡng xem lại bằng con số. Bài này chỉ cách có con số đó. Mục đích không phải là chính xác tới từng GB, mà là biết đáp án thuộc cỡ 10 GB, 1 TB hay 100 TB, vì ba cỡ đó dẫn tới ba thiết kế khác nhau.

## Từ mỗi ngày sang mỗi giây

Một ngày có 86 400 giây, làm tròn thành 100 000 để nhẩm. Một triệu việc mỗi ngày là khoảng 10–12 việc mỗi giây.

Người dùng không rải đều. Nhân với **hệ số cao điểm**: lấy từ số liệu cũ nếu có, còn không thì giả sử 5 đến 10.

## Dung lượng: hàng, chỗ trống, index, bản sao

```
bảng   = số hàng × byte mỗi hàng ÷ độ đầy trang
index  = số hàng × (byte khóa + con trỏ) ÷ độ đầy trang
tổng   = (bảng + các index) × số bản, gồm cả bản sao lưu
```

Bài 033 cho thấy trang ít khi đầy hẳn. Lấy 70% là một giả định an toàn.

## Kết nối: định luật Little

Số việc đang chạy cùng lúc = số việc đến mỗi giây × thời gian mỗi việc. 1000 truy vấn mỗi giây, mỗi truy vấn 5 ms, thì trung bình có 5 truy vấn đang chạy.

# Ví dụ

## Ví dụ mẫu (I Do): cửa hàng 200 000 đơn mỗi ngày

Các công thức nằm trong `estimate.py`:

```python
# module: back-of-envelope sizing. Every function takes assumptions and returns one number.
SECONDS_PER_DAY = 86_400
GB = 1_000_000_000


def average_per_second(events_per_day):
    return events_per_day / SECONDS_PER_DAY


def peak_per_second(events_per_day, peak_factor):
    return average_per_second(events_per_day) * peak_factor


def table_bytes(rows, bytes_per_row, fill=0.7):
    """`fill` is how full the pages are on average."""
    return rows * bytes_per_row / fill


def index_bytes(rows, key_bytes, pointer_bytes=8, fill=0.7):
    return rows * (key_bytes + pointer_bytes) / fill


def connections_needed(queries_per_second, seconds_per_query):
    """Little's law: work in progress = arrival rate x time per item."""
    return queries_per_second * seconds_per_query
```

Áp dụng (`demo.py`):

```python
from estimate import GB, average_per_second, connections_needed, index_bytes, peak_per_second, table_bytes

orders_per_day = 200_000
years = 3
rows = orders_per_day * 365 * years

print(f"rows after {years} years: {rows:,}")
print(f"average writes: {average_per_second(orders_per_day):.1f}/s")
print(f"peak writes (x10): {peak_per_second(orders_per_day, 10):.0f}/s")

table = table_bytes(rows, bytes_per_row=200)
indexes = 3 * index_bytes(rows, key_bytes=8)
print(f"table: {table / GB:.0f} GB, three indexes: {indexes / GB:.0f} GB")

copies = 2
backups = 7
total = (table + indexes) * (copies + backups)
print(f"with {copies} copies and {backups} daily backups: {total / GB:.0f} GB")

reads = peak_per_second(orders_per_day * 50, 10)
print(f"peak reads (50 per order): {reads:.0f}/s")
print(f"connections busy at 5 ms per query: {connections_needed(reads, 0.005):.0f}")
```

```
rows after 3 years: 219,000,000
average writes: 2.3/s
peak writes (x10): 23/s
table: 63 GB, three indexes: 15 GB
with 2 copies and 7 daily backups: 698 GB
peak reads (50 per order): 1157/s
connections busy at 5 ms per query: 6
```

Đọc kết quả như khi trình bày cho đội:

1. **Ghi rất ít.** 23 lần mỗi giây lúc cao điểm là việc nhẹ với một máy.
2. **Dữ liệu vừa phải.** 78 GB gồm cả index. Một máy chứa được.
3. **Sao lưu mới là phần lớn.** Hai bản chạy và bảy bản sao lưu đẩy tổng lên gần 700 GB. Bản sao lưu nén được, nên con số thật nhỏ hơn.
4. **Đọc là thứ cần để ý.** Khoảng 1200 truy vấn mỗi giây. Với 5 ms mỗi truy vấn, chỉ 6 kết nối bận. Một pool vài chục kết nối là đủ.

Kết luận: một máy chính, một bản sao đọc, chưa cần phân mảnh.

## Kiểm tra bằng dữ liệu mẫu

Con số 200 byte mỗi hàng là đoán. Tạo 100 000 hàng giống thật rồi đo (`check_with_sample.py`):

```python
import sqlite3

from estimate import table_bytes

ROWS = 100_000
conn = sqlite3.connect(":memory:")
conn.execute("""CREATE TABLE orders (
    id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL, status TEXT NOT NULL,
    created_at TEXT NOT NULL, address TEXT NOT NULL, total INTEGER NOT NULL)""")
conn.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?)", (
    (n, n % 5000, "done", "2026-01-01T10:00:00", "12 Tran Phu, Hue" + "." * (n % 40), n % 900_000)
    for n in range(1, ROWS + 1)))


def database_bytes():
    pages = conn.execute("PRAGMA page_count").fetchone()[0]
    return pages * conn.execute("PRAGMA page_size").fetchone()[0]


table = database_bytes()
conn.execute("CREATE INDEX idx_orders_customer ON orders (customer_id)")
index = database_bytes() - table

print(f"guess:    {table_bytes(ROWS, 200) / ROWS:.0f} bytes per row, pages included")
print(f"measured: {table / ROWS:.0f} bytes per row, index {index / ROWS:.0f} bytes per row")
```

```
guess:    286 bytes per row, pages included
measured: 77 bytes per row, index 11 bytes per row
```

Ước lượng cao hơn số đo gần bốn lần. Lý do: số nguyên trong SQLite lưu gọn, địa chỉ mẫu ngắn, và hàng được thêm theo thứ tự nên trang gần đầy.

Đừng mang số 77 sang PostgreSQL. Ở đó mỗi hàng có thêm phần đầu 23 byte, và phiên bản cũ của hàng chiếm chỗ cho tới khi được dọn. Hãy đo trên đúng sản phẩm sẽ dùng, với dữ liệu giống thật nhất có thể.

## Cùng làm (We Do): ứng dụng nhắn tin

Một triệu người dùng mỗi ngày, mỗi người gửi 20 tin, mỗi tin 300 byte kể cả phần đầu. Hệ số cao điểm là 5. Điền vào chỗ trống, được phép làm tròn một ngày thành 100 000 giây:

```
Tin mỗi ngày:          ____
Ghi trung bình:        ____ /s
Ghi cao điểm:          ____ /s
Dữ liệu một năm:       ____ TB   (nhớ chia cho độ đầy trang 0.7)
```

Đáp án nhẩm: 20 triệu; 200/s; 1000/s; 20 triệu × 365 × 300 byte ≈ 2,2 TB, chia 0,7 thành khoảng 3,1 TB. Tính kỹ (`we_do.py`):

```python
from estimate import GB, peak_per_second, table_bytes

messages_per_day = 1_000_000 * 20
print(f"peak writes: {peak_per_second(messages_per_day, 5):.0f}/s")
print(f"one year: {table_bytes(messages_per_day * 365, 300) / GB:.0f} GB")
```

```
peak writes: 1157/s
one year: 3129 GB
```

Số nhẩm sai chưa tới 15%, đủ để quyết định. Khác với cửa hàng, ở đây dữ liệu tăng 3 TB mỗi năm. Phân vùng theo tháng và chuyển tin cũ sang nơi rẻ hơn cần được bàn từ đầu.

## Tự làm (You Do)

1. Lúc cao điểm có 400 truy vấn mỗi giây, mỗi truy vấn 20 ms. Bao nhiêu kết nối bận?
2. Viết `days_until_full`: đĩa 500 GB, đã dùng 200 GB, mỗi ngày thêm một triệu hàng 300 byte, luôn chừa trống 20%. Còn bao nhiêu ngày?
3. Bảng log nhận 10 triệu dòng mỗi ngày, 150 byte mỗi dòng, giữ 30 ngày. Bảng ổn định ở cỡ nào?

Lời giải (`you_do.py`):

```python
from estimate import connections_needed, table_bytes


def days_until_full(disk_bytes, used_bytes, rows_per_day, bytes_per_row, keep_free=0.2):
    """Exercise 2: days left before the disk passes its safe limit."""
    usable = disk_bytes * (1 - keep_free) - used_bytes
    return int(usable // table_bytes(rows_per_day, bytes_per_row))


if __name__ == "__main__":
    print("connections:", connections_needed(400, 0.02))
    print("days left:", days_until_full(500e9, 200e9, 1_000_000, 300))
    print("log table after 30 days:", round(table_bytes(10_000_000 * 30, 150) / 1e9), "GB")
```

```
connections: 8.0
days left: 466
log table after 30 days: 64 GB
```

# Lỗi hay gặp

## 1. Lấy trung bình cả ngày

`misconception_average.py` có một giờ khuyến mãi:

```python
from estimate import average_per_second

events = [("quiet hour", 50_000), ("lunch flash sale", 1_800_000)]
total = sum(count for _, count in events)
print(f"average over the day: {average_per_second(total):.0f}/s")
for name, count in events:
    print(f"{name}: {count / 3600:.0f}/s")
```

```
average over the day: 21/s
quiet hour: 14/s
lunch flash sale: 500/s
```

Vì sao: trung bình 21/s che mất giờ có 500/s, tức gấp hơn 20 lần. Hệ thống sập đúng vào giờ bán được nhiều nhất. Sửa: thiết kế theo giờ cao điểm, và hỏi bộ phận kinh doanh về các đợt khuyến mãi.

## 2. Chỉ tính bảng, quên phần còn lại

Index, bản sao, bản sao lưu, WAL và chỗ trống để dựng lại index đều cần đĩa. Trong ví dụ mẫu, bảng 63 GB trở thành gần 700 GB. Sửa: dùng đủ công thức ở phần Giải thích.

## 3. Đặt pool thật lớn cho chắc

Có 6 truy vấn chạy cùng lúc mà mở 500 kết nối thì không nhanh hơn. Mỗi kết nối PostgreSQL là một tiến trình tốn bộ nhớ, và quá nhiều truy vấn chạy đồng thời làm chúng tranh nhau CPU. Sửa: tính bằng định luật Little, nhân thêm 2–3 lần dự phòng, rồi đo.

## 4. Đưa ra một con số không kèm giả định

"Cần 698 GB" nghe chính xác, nhưng không ai kiểm tra được. Sửa: viết "khoảng 700 GB, với 200 byte mỗi hàng, giữ 3 năm, 7 bản sao lưu". Khi giả định đổi, người khác tính lại được.

# Tóm tắt

- Một triệu việc mỗi ngày là khoảng 12 việc mỗi giây; nhân thêm hệ số cao điểm.
- Dung lượng = (bảng + index) ÷ độ đầy trang × số bản.
- Kết nối bận = truy vấn mỗi giây × thời gian mỗi truy vấn.
- Đo trên dữ liệu mẫu để sửa giả định về kích thước hàng.
- Con số luôn đi kèm giả định.

Bài tiếp theo: `038-capstone-teaching`, chọn một chủ đề của track và dạy lại cho người mới.
