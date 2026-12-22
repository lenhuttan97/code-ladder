---
title: "Partition và sharding: chia nhỏ dữ liệu lớn"
track: database/core
level: L3
prereqs:
  - tracks/database/core/L3-senior/031-replication-concepts
status: verified
scene3d: null
sources:
  - https://www.postgresql.org/docs/current/ddl-partitioning.html
  - https://dev.mysql.com/doc/refman/8.4/en/partitioning-limitations-partitioning-keys-unique-keys.html
  - https://docs.python.org/3/reference/datamodel.html#object.__hash__
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt partition (chia trong một máy) và sharding (chia ra nhiều máy).
2. Chọn khóa chia dựa trên truy vấn thật và nhận ra khóa gây lệch.
3. Viết truy vấn đi qua một shard và truy vấn phải hỏi mọi shard.
4. Nêu những thứ bị mất khi sharding, và các cách cần thử trước.

# Giải thích

Bài 031 thêm replica để chia tải **đọc**. Nhưng mỗi replica vẫn chứa toàn bộ dữ liệu, và mọi lệnh ghi vẫn qua một máy. Khi một bảng
quá lớn, hoặc lượng ghi vượt sức một máy, ta phải chia chính dữ liệu.

## Partition: một bảng, nhiều mảnh, một máy

**Partition** chia một bảng lớn thành nhiều bảng con theo một cột. PostgreSQL có ba kiểu:

- `RANGE`: theo khoảng, như từng tháng;
- `LIST`: theo danh sách giá trị, như từng quốc gia;
- `HASH`: theo giá trị băm, để rải đều.

Ứng dụng vẫn thấy một bảng. Được hai lợi ích chính:

- **Partition pruning**: truy vấn có điều kiện trên cột chia chỉ đọc những mảnh liên quan.
- Xóa dữ liệu cũ bằng cách bỏ cả mảnh, nhanh hơn nhiều so với `DELETE` từng hàng.

Tài liệu PostgreSQL gợi ý chỉ nên làm khi bảng lớn hơn bộ nhớ của máy chủ.

## Sharding: nhiều máy, mỗi máy một phần

**Sharding** đặt mỗi phần dữ liệu trên một cơ sở dữ liệu riêng, gọi là **shard**. Cột quyết định hàng nằm ở đâu là **khóa shard**.

Sharding chia được cả lượng ghi lẫn dung lượng, nhưng mỗi shard không biết gì về các shard khác. Bạn mất:

- `JOIN` và khóa ngoại giữa các shard;
- giao dịch thông thường bao trùm nhiều shard;
- `UNIQUE` và `id` tự tăng trên toàn hệ thống.

Ứng dụng, hoặc một lớp trung gian, phải tự lo những việc này.

# Ví dụ

## Ví dụ mẫu (I Do)

### Partition theo tháng

PostgreSQL có sẵn cú pháp (đoạn này không chạy trong bài):

```sql
CREATE TABLE orders (id BIGINT, created_on DATE NOT NULL, total INTEGER)
    PARTITION BY RANGE (created_on);
CREATE TABLE orders_2026_02 PARTITION OF orders
    FOR VALUES FROM ('2026-02-01') TO ('2026-03-01');
```

SQLite không có partition, nên `partitions.py` làm bằng tay để thấy rõ bên trong:

```python
"""Range partitioning by month, done by hand: one table per month."""
import sqlite3

MONTHS = ("2026_01", "2026_02", "2026_03")


def partition_of(created_on):
    """'2026-02-14' -> 'orders_2026_02'. Unknown months are refused."""
    month = created_on[:7].replace("-", "_")
    if month not in MONTHS:
        raise ValueError(f"no partition for {created_on}")
    return f"orders_{month}"


def create():
    conn = sqlite3.connect(":memory:")
    for month in MONTHS:
        conn.execute(f"CREATE TABLE orders_{month} (id INTEGER, created_on TEXT, total INTEGER)")
    return conn


def insert(conn, order_id, created_on, total):
    conn.execute(f"INSERT INTO {partition_of(created_on)} VALUES (?, ?, ?)", (order_id, created_on, total))


def total_between(conn, first_day, last_day):
    """Read only the partitions that can hold matching rows. Return (total, tables read)."""
    wanted = [m for m in MONTHS if first_day[:7] <= m.replace("_", "-") <= last_day[:7]]
    total = 0
    for month in wanted:
        total += conn.execute(
            f"SELECT COALESCE(SUM(total), 0) FROM orders_{month} WHERE created_on BETWEEN ? AND ?",
            (first_day, last_day),
        ).fetchone()[0]
    return total, len(wanted)


if __name__ == "__main__":
    conn = create()
    for order_id in range(1, 91):
        month, day = divmod(order_id - 1, 30)
        insert(conn, order_id, f"2026-{month + 1:02d}-{day % 28 + 1:02d}", 10)
    print("February:", total_between(conn, "2026-02-01", "2026-02-28"))
    print("quarter :", total_between(conn, "2026-01-01", "2026-03-31"))
    conn.execute("DROP TABLE orders_2026_01")
    print("January removed with one DROP TABLE")
```

```
February: (300, 1)
quarter : (900, 3)
January removed with one DROP TABLE
```

Số thứ hai trong ngoặc là số bảng đã đọc. Hỏi riêng tháng 2 chỉ đọc 1 bảng, hỏi cả quý đọc 3 bảng. Một truy vấn không có điều kiện
ngày sẽ phải đọc mọi mảnh, nên partition theo ngày không giúp gì cho nó.

### Shard theo khách

`shards.py` rải đơn hàng ra 4 cơ sở dữ liệu theo `customer_id`:

```python
"""Hash sharding: every shard is a separate database that knows nothing about the others."""
import hashlib
import sqlite3


def shard_of(customer_id, shard_count):
    """Same customer, same shard, on every machine and in every run."""
    digest = hashlib.sha256(str(customer_id).encode()).digest()
    return int.from_bytes(digest[:8]) % shard_count


class ShardedOrders:
    def __init__(self, shard_count):
        self.shards = [sqlite3.connect(":memory:") for _ in range(shard_count)]
        self.queries = 0
        for shard in self.shards:
            shard.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, total INTEGER)")

    def add(self, order_id, customer_id, total):
        shard = self.shards[shard_of(customer_id, len(self.shards))]
        shard.execute("INSERT INTO orders VALUES (?, ?, ?)", (order_id, customer_id, total))

    def _read(self, shard, sql, args=()):
        self.queries += 1
        return shard.execute(sql, args).fetchall()

    def of_customer(self, customer_id):
        """The shard key is known: ask one shard."""
        shard = self.shards[shard_of(customer_id, len(self.shards))]
        return self._read(shard, "SELECT id, total FROM orders WHERE customer_id = ? ORDER BY id", (customer_id,))

    def biggest(self, limit):
        """No shard key: ask every shard, then merge the partial answers."""
        rows = []
        for shard in self.shards:
            rows += self._read(shard, "SELECT total, id FROM orders ORDER BY total DESC, id LIMIT ?", (limit,))
        return sorted(rows, key=lambda row: (-row[0], row[1]))[:limit]


def sample(shard_count=4):
    store = ShardedOrders(shard_count)
    for order_id in range(1, 1001):
        store.add(order_id, customer_id=order_id % 200 + 1, total=order_id * 7 % 1000)
    return store


if __name__ == "__main__":
    store = sample()
    print("rows per shard:", [s.execute("SELECT COUNT(*) FROM orders").fetchone()[0] for s in store.shards])
    print("customer 7:", store.of_customer(7), "| queries:", store.queries)
    store.queries = 0
    print("top 3:", store.biggest(3), "| queries:", store.queries)
```

```
rows per shard: [275, 225, 250, 250]
customer 7: [(6, 42), (206, 442), (406, 842), (606, 242), (806, 642)] | queries: 1
top 3: [(999, 857), (998, 714), (997, 571)] | queries: 4
```

- Hỏi đơn của khách 7: biết khóa shard nên chỉ hỏi **1** shard.
- Hỏi 3 đơn lớn nhất: không biết chúng ở đâu, phải hỏi cả **4** shard rồi gộp. Kiểu này gọi là **scatter-gather**, và nó chậm bằng
  shard chậm nhất.
- Mỗi shard trả về 3 đơn lớn nhất của nó. Lấy ít hơn 3 thì có thể sót, vì cả ba đơn lớn nhất có thể nằm chung một shard.
- `shard_of` dùng SHA-256 thay cho `hash()` của Python, vì `hash()` của chuỗi đổi sau mỗi lần khởi động chương trình.

Chọn `customer_id` làm khóa shard vì phần lớn màn hình hỏi theo một khách. Khóa shard tốt cần xuất hiện trong hầu hết truy vấn, có nhiều
giá trị khác nhau, và không dồn vào vài giá trị.

## Cùng làm (We Do): thêm shard thứ năm

Với `hash % 4`, đổi thành `hash % 5` khiến phần lớn khách đổi chỗ. Cách khác: băm khách vào 1000 **ngăn** cố định, rồi lưu bảng "ngăn nào ở shard
nào". Khi thêm shard, chỉ chuyển một số ngăn. Điền chỗ trống:

```python
before = {bucket: bucket % 4 for bucket in range(1000)}
# The new shard (number 4) takes over every fifth bucket.
after = {bucket: ____ if bucket % ____ == 0 else ____ for bucket, shard in before.items()}

buckets = [shard_of(customer, ____) for customer in CUSTOMERS]
moved = sum(before[b] != after[b] for b in buckets)
```

Gợi ý: số ngăn không bao giờ đổi. Vậy một khách có đổi ngăn khi thêm shard không? Những ngăn không được chọn thì ở đâu?

Đáp án (`we_do_resharding.py`):

```python
"""How many customers must move when 4 shards become 5?"""
from shards import shard_of

CUSTOMERS = range(1, 10_001)
BUCKETS = 1000


def moved_with_modulo():
    return sum(shard_of(c, 4) != shard_of(c, 5) for c in CUSTOMERS)


def moved_with_buckets():
    """Customer -> fixed bucket -> shard. A new shard takes over a fifth of the buckets."""
    before = {bucket: bucket % 4 for bucket in range(BUCKETS)}
    after = {bucket: 4 if bucket % 5 == 0 else shard for bucket, shard in before.items()}
    buckets = [shard_of(c, BUCKETS) for c in CUSTOMERS]
    return sum(before[b] != after[b] for b in buckets)


if __name__ == "__main__":
    print(f"modulo : {moved_with_modulo() / len(CUSTOMERS):.0%} of customers move")
    print(f"buckets: {moved_with_buckets() / len(CUSTOMERS):.0%} of customers move")
```

```
modulo : 80% of customers move
buckets: 20% of customers move
```

Shard mới cần giữ một phần năm dữ liệu, nên 20% là mức tối thiểu phải chuyển. Dùng `hash % N` thì phải chuyển gấp bốn.

## Tự làm (You Do)

1. Ứng dụng nhắn tin có bảng `messages(id, room_id, sender_id, sent_at)`. Màn hình chính là "tin mới nhất của một phòng". Chọn khóa shard và nói
   truy vấn nào sẽ phải hỏi mọi shard.
2. Viết `average_total(store)` tính giá trị đơn trung bình trên mọi shard. Vì sao không được lấy trung bình của các trung bình?
3. Viết `new_id(shard_index, sequence, shard_count)` để các shard tự tạo `id` mà không trùng nhau.

Lời giải bài 1: `room_id`. "Mọi tin của một người gửi" phải hỏi mọi shard. Phòng rất đông có thể làm một shard quá tải, nên cần theo dõi.

Lời giải bài 2 và 3 (`you_do.py`, kiểm tra bằng `test_sharding.py`):

```python
"""Solutions for the exercises."""


def average_total(store):
    """Exercise 2: add up sums and counts; an average of averages is wrong."""
    parts = [s.execute("SELECT COALESCE(SUM(total), 0), COUNT(*) FROM orders").fetchone() for s in store.shards]
    total, count = (sum(column) for column in zip(*parts))
    return total / count if count else None


def new_id(shard_index, sequence, shard_count):
    """Exercise 3: ids that never collide, without asking other shards."""
    return sequence * shard_count + shard_index
```

Bài 2: shard có 1 đơn và shard có 1000 đơn sẽ nặng ngang nhau nếu lấy trung bình của trung bình. Bài 3 đơn giản nhưng phụ thuộc `shard_count`: đổi
số shard thì công thức có thể sinh trùng `id` cũ. Hệ thống thật thường dùng UUID.

# Lỗi hay gặp

## 1. Chọn khóa shard bị lệch

`misconception_hot_shard.py` so hai khóa trên 1000 đơn, trong đó 900 đơn từ Việt Nam:

```python
"""Sharding by a skewed key: most rows land on one shard."""
from collections import Counter

from shards import shard_of

orders = [("Vietnam", n) for n in range(900)] + [("Laos", n) for n in range(60)] + [("Japan", n) for n in range(40)]
by_country = Counter(shard_of(country, 4) for country, _ in orders)
by_customer = Counter(shard_of(f"{country}-{n}", 4) for country, n in orders)
print("by country :", [by_country[i] for i in range(4)])
print("by customer:", [by_customer[i] for i in range(4)])
```

```
by country : [40, 0, 960, 0]
by customer: [234, 260, 226, 280]
```

Vì sao: mọi đơn của một nước vào cùng một shard. Có 4 máy nhưng một máy làm 96% công việc, hai máy ngồi không. Hàm băm không cứu được, vì cùng
giá trị luôn cho cùng kết quả.

Sửa: chọn cột có nhiều giá trị và phân bố đều, như `customer_id`.

## 2. Quên tạo partition cho tháng mới

`broken_no_partition.py` ghi đơn ngày 1 tháng 4:

```
ERROR: no partition for 2026-04-01
```

Vì sao: chưa có mảnh nào nhận giá trị đó. PostgreSQL cũng từ chối, trừ khi bảng có partition `DEFAULT`. Lỗi kiểu này hay nổ ra lúc 0 giờ ngày đầu
tháng.

Sửa: tạo trước vài tháng bằng tác vụ định kỳ, và cảnh báo khi sắp hết.

## 3. Đặt `UNIQUE` không chứa cột chia

Trên PostgreSQL, bảng chia theo `created_on` không thể có `PRIMARY KEY (id)`. Khóa chính và `UNIQUE` phải chứa mọi cột chia. MySQL cũng có quy định
tương tự.

Vì sao: mỗi mảnh có index riêng và chỉ kiểm tra trùng trong mảnh của nó.

Sửa: dùng `PRIMARY KEY (id, created_on)`, và hiểu rằng ràng buộc này không còn cấm một `id` xuất hiện ở hai ngày.

## 4. Sharding quá sớm

Bảng vài triệu hàng chậm thường do thiếu index. Sharding lúc đó thêm rất nhiều việc mà không chữa đúng bệnh, và gần như không quay lại được.

Sửa: thử theo thứ tự: đọc kế hoạch và thêm index (026), bỏ N+1 (029), dùng máy mạnh hơn, thêm replica cho lượng đọc (031), partition, rồi mới tới
sharding.

# Tóm tắt

- Partition chia bảng trong một máy; sharding chia dữ liệu ra nhiều máy.
- Partition chỉ giúp đọc nhanh khi truy vấn có điều kiện trên cột chia.
- Có khóa shard thì hỏi một shard; không có thì phải hỏi tất cả rồi gộp.
- Khóa lệch dồn việc vào một shard, dù có băm.
- Ngăn cố định giúp thêm shard mà chỉ chuyển phần tối thiểu.
- Sharding là lựa chọn cuối, sau index, replica và partition.

Bài tiếp theo: `033-b-tree-internals`, mở index ra xem bên trong.
