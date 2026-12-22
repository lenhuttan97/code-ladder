---
title: "Sao chép dữ liệu: primary, replica và độ trễ"
track: database/core
level: L3
prereqs:
  - tracks/database/core/L3-senior/030-backup-concepts
status: verified
scene3d: null
sources:
  - https://www.postgresql.org/docs/current/high-availability.html
  - https://www.postgresql.org/docs/current/warm-standby.html
  - https://www.postgresql.org/docs/current/different-replication-solutions.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vai trò của primary và replica qua đường đi của một lần ghi.
2. So sánh sao chép đồng bộ và bất đồng bộ về tốc độ và dữ liệu có thể mất.
3. Tái hiện và sửa lỗi "vừa lưu xong mà không thấy" do độ trễ.
4. Nói vì sao replica không thay được bản sao lưu.

# Giải thích

Bài 030 khôi phục dữ liệu từ bản sao lưu, nhưng phải mất hàng chục phút. **Sao chép** (replication) giữ sẵn một máy khác
chạy cùng dữ liệu, nên chuyển sang nhanh hơn nhiều.

## Primary và replica

- **Primary**: máy duy nhất nhận lệnh ghi.
- **Replica** (PostgreSQL gọi là standby): nhận nhật ký thay đổi từ primary và áp dụng lại theo đúng thứ tự. Nó có thể
  phục vụ lệnh đọc.

Cơ chế giống PITR ở bài 030: chạy lại nhật ký. Khác ở chỗ replica chạy lại liên tục, không dừng.

Replica giúp hai việc: chia bớt lượng **đọc**, và sẵn sàng thay primary. Nó không giúp ghi nhanh hơn, vì mọi lệnh ghi vẫn
qua một máy.

## Đồng bộ và bất đồng bộ

Primary báo "đã xong" cho ứng dụng vào lúc nào?

| | Bất đồng bộ | Đồng bộ |
|---|---|---|
| Báo xong khi | Primary đã chốt | Replica cũng đã xác nhận |
| Tốc độ ghi | Nhanh | Chờ thêm một vòng mạng |
| Primary hỏng ngay sau đó | Có thể mất lần ghi cuối | Lần ghi đã báo xong vẫn còn |
| Replica chết | Ghi bình thường | Lệnh ghi bị treo nếu không còn replica nào xác nhận |

PostgreSQL mặc định bất đồng bộ.

## Độ trễ

**Độ trễ sao chép** (replication lag) là phần thay đổi primary đã chốt mà replica chưa áp dụng. Thường dưới một giây, nhưng
tăng lên khi replica quá tải hoặc mạng chậm. Đọc từ replica nghĩa là chấp nhận đọc dữ liệu cũ.

# Ví dụ

`cluster.py` mô phỏng một cụm máy. Mỗi máy là một cơ sở dữ liệu SQLite riêng, và nhật ký là danh sách lệnh:

```python
"""One primary and its replicas. Each server is a separate SQLite database."""
import sqlite3


def new_server():
    conn = sqlite3.connect(":memory:", isolation_level=None)
    conn.execute("CREATE TABLE profiles (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
    return conn


class Cluster:
    def __init__(self, replica_count=1, synchronous=False):
        self.primary = new_server()
        self.replicas = [new_server() for _ in range(replica_count)]
        self.applied = [0] * replica_count
        self.log = []
        self.synchronous = synchronous

    def write(self, sql, args=()):
        """Commit on the primary and return the log position of this write."""
        self.primary.execute(sql, args)
        self.log.append((sql, args))
        if self.synchronous:
            for index in range(len(self.replicas)):
                self.catch_up(index)
        return len(self.log)

    def catch_up(self, index):
        """Replay the changes this replica has not applied yet, in order."""
        for sql, args in self.log[self.applied[index]:]:
            self.replicas[index].execute(sql, args)
        self.applied[index] = len(self.log)

    def lag(self, index):
        """Number of committed changes the replica has not applied."""
        return len(self.log) - self.applied[index]


def names(conn):
    return [name for (name,) in conn.execute("SELECT name FROM profiles ORDER BY id")]
```

Mô phỏng này gọi `catch_up` bằng tay để ta điều khiển được độ trễ. Hệ thật truyền nhật ký qua mạng liên tục, và PostgreSQL
truyền thay đổi ở mức trang dữ liệu chứ không truyền câu SQL.

## Ví dụ mẫu (I Do)

### Theo dõi độ trễ

Ghi hai lần, xem replica trước và sau khi đuổi kịp (`demo.py`):

```python
from cluster import Cluster, names

cluster = Cluster()
cluster.write("INSERT INTO profiles VALUES (?, ?)", (1, "Lan"))
cluster.write("INSERT INTO profiles VALUES (?, ?)", (2, "Minh"))
print("primary:", names(cluster.primary))
print("replica:", names(cluster.replicas[0]), "| lag:", cluster.lag(0))
cluster.catch_up(0)
print("replica:", names(cluster.replicas[0]), "| lag:", cluster.lag(0))
```

```
primary: ['Lan', 'Minh']
replica: [] | lag: 2
replica: ['Lan', 'Minh'] | lag: 0
```

`applied` là vị trí replica đã chạy tới trong nhật ký. Độ trễ là khoảng cách từ đó tới cuối nhật ký.

### Primary hỏng

Đưa một replica lên làm primary gọi là **failover**. `failover.py` cho primary chết ngay sau khi chốt "Minh":

```python
"""The primary dies right after a commit. What does the promoted replica hold?"""
from cluster import Cluster, names


def crash_after_commit(synchronous):
    cluster = Cluster(synchronous=synchronous)
    cluster.write("INSERT INTO profiles VALUES (?, ?)", (1, "Lan"))
    cluster.catch_up(0)
    cluster.write("INSERT INTO profiles VALUES (?, ?)", (2, "Minh"))
    cluster.primary.close()
    return names(cluster.replicas[0])


print("asynchronous:", crash_after_commit(synchronous=False))
print("synchronous :", crash_after_commit(synchronous=True))
```

```
asynchronous: ['Lan']
synchronous : ['Lan', 'Minh']
```

Ở chế độ bất đồng bộ, ứng dụng đã được báo "lưu thành công" mà Minh biến mất. Ở chế độ đồng bộ, Minh còn. Cái giá là mỗi lần
ghi phải chờ replica.

Không nhất thiết chọn một chế độ cho cả hệ thống. PostgreSQL cho đặt `synchronous_commit` theo từng giao dịch, nên lệnh chuyển
tiền có thể chờ còn lượt xem trang thì không.

## Cùng làm (We Do): đọc ở đâu cho đúng?

Sau khi ghi, ta giữ lại **vị trí nhật ký** của lần ghi đó. Điền chỗ trống để người dùng luôn thấy thay đổi của chính mình:

```python
def choose_server(cluster, last_write):
    for index, position in enumerate(cluster.applied):
        if position ____ last_write:
            return f"replica {index}", cluster.replicas[index]
    return "____", cluster.____
```

Gợi ý: replica nào chắc chắn đã có lần ghi của người này? Nếu không có replica nào như vậy thì còn máy nào?

Đáp án (`we_do_routing.py`):

```python
def choose_server(cluster, last_write):
    for index, position in enumerate(cluster.applied):
        if position >= last_write:
            return f"replica {index}", cluster.replicas[index]
    return "primary", cluster.primary
```

```
replicas behind: read from primary: ['Lan']
replica 1 caught up: read from replica 1: ['Lan']
another user, no write: replica 0
```

Người không ghi gì có `last_write` là 0, nên luôn đọc được từ replica. Chỉ người vừa ghi mới có lúc phải về primary, và primary
không bị dồn tải.

Bảo đảm này gọi là **read-your-writes**. Cách đơn giản hơn là cho người vừa ghi đọc từ primary trong vài giây. Cách đó dễ viết,
nhưng sai khi độ trễ vượt quá số giây đã chọn.

## Tự làm (You Do)

Lời giải nằm trong `code/you_do.py`, và `test_replication.py` kiểm tra chúng.

1. `pick_new_primary(applied)`: primary chết, `applied` là vị trí của từng replica. Đưa máy nào lên?
2. `lost_writes(log_length, applied)`: mất bao nhiêu thay đổi đã chốt?
3. `usable_replicas(applied, log_length, max_lag)`: trả về các replica đủ mới để phục vụ đọc.

Lời giải:

```python
"""Solutions for the exercises."""


def pick_new_primary(applied):
    """Exercise 1: promote the replica that applied the most changes."""
    return max(range(len(applied)), key=lambda index: applied[index])


def lost_writes(log_length, applied):
    """Exercise 2: committed changes that no replica received before the crash."""
    return log_length - max(applied)


def usable_replicas(applied, log_length, max_lag):
    """Exercise 3: replicas fresh enough to serve reads."""
    return [index for index, position in enumerate(applied) if log_length - position <= max_lag]
```

Với nhật ký dài 10 và `applied = [7, 9, 8]`: chọn replica 1, mất 1 thay đổi.

# Lỗi hay gặp

## 1. Ghi vào primary rồi đọc ngay từ replica

`broken_read_after_write.py` đổi tên thành "Lan Anh" rồi tải lại trang:

```python
"""Save a new name, then load the profile page from a replica."""
from cluster import Cluster, names

cluster = Cluster()
cluster.write("INSERT INTO profiles VALUES (?, ?)", (1, "Lan"))
cluster.catch_up(0)

cluster.write("UPDATE profiles SET name = ? WHERE id = ?", ("Lan Anh", 1))
print("page shows:", names(cluster.replicas[0])[0])
```

```
page shows: Lan
```

Vì sao: replica chưa áp dụng lần ghi mới. Người dùng tưởng lưu hỏng nên bấm lưu lần nữa. Máy lập trình viên chỉ có một cơ sở dữ
liệu nên không bao giờ gặp lỗi này.

Sửa: dùng `choose_server`, hoặc hiển thị luôn dữ liệu vừa gửi lên thay vì đọc lại.

## 2. Coi replica là bản sao lưu

`misconception_replica_is_backup.py` chạy một lệnh xóa nhầm:

```python
"""A replica copies mistakes too."""
from cluster import Cluster, names

cluster = Cluster(synchronous=True)
cluster.write("INSERT INTO profiles VALUES (?, ?)", (1, "Lan"))
cluster.write("DELETE FROM profiles")
print("primary:", names(cluster.primary))
print("replica:", names(cluster.replicas[0]))
```

```
primary: []
replica: []
```

Vì sao: replica sao chép **mọi** thay đổi, kể cả thay đổi sai. Sao chép càng nhanh thì sai sót lan càng nhanh.

Sửa: replica chống máy hỏng, bản sao lưu chống người sai. Hệ thống thật cần cả hai.

## 3. Hai máy cùng nghĩ mình là primary

Mạng đứt, replica không liên lạc được với primary nên tự lên thay, trong khi primary cũ vẫn sống và vẫn nhận lệnh ghi. Hai máy có hai
lịch sử khác nhau và không tự gộp lại được. Tình huống này gọi là **split-brain**.

Sửa: bảo đảm primary cũ đã bị ngắt trước khi đưa máy mới lên, và để công cụ failover có bỏ phiếu đa số quyết định thay cho một máy
tự quyết.

# Tóm tắt

- Primary nhận ghi; replica chạy lại nhật ký và có thể phục vụ đọc.
- Bất đồng bộ nhanh nhưng có thể mất lần ghi cuối; đồng bộ an toàn hơn nhưng ghi chậm hơn.
- Độ trễ khiến người dùng có thể không thấy thay đổi của chính mình.
- Khi failover, chọn replica đi xa nhất và ngắt hẳn primary cũ.
- Replica không thay được bản sao lưu.

Bài tiếp theo: `032-partitioning-sharding`, khi dữ liệu quá lớn cho một bảng hoặc một máy.
