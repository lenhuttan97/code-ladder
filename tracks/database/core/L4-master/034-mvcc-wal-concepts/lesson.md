---
title: ""MVCC và WAL: đọc không chờ ghi, sập nguồn không mất dữ liệu""
track: database/core
level: L4
prereqs:
  - tracks/database/core/L3-senior/027-isolation-levels
status: verified
scene3d: null
sources:
  - https://sqlite.org/wal.html
  - https://www.postgresql.org/docs/current/mvcc-intro.html
  - https://www.postgresql.org/docs/current/wal-intro.html
  - https://www.postgresql.org/docs/current/routine-vacuuming.html  # old row versions and VACUUM
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao người đọc không phải chờ người ghi khi có nhiều phiên bản của một hàng.
2. Chỉ ra một giao dịch thấy phiên bản nào, dựa vào ảnh chụp của nó.
3. Phục hồi dữ liệu sau khi sập bằng cách đọc nhật ký.
4. Nêu cái giá của hai kỹ thuật: phiên bản cũ phải dọn, dữ liệu phải ghi hai lần.

# Giải thích

Bài 027 cho thấy các mức cô lập khác nhau thế nào khi nhìn từ ngoài. Bài này trả lời hai câu hỏi bên trong: làm sao một báo cáo dài vẫn thấy số liệu nhất quán khi người khác đang ghi, và làm sao dữ liệu đã `COMMIT` sống sót khi mất điện?

## Nhiều phiên bản thay cho ghi đè

Cách đơn giản để bảo vệ người đọc là khóa: ai đang đọc thì người ghi phải chờ. Một báo cáo chạy 10 phút sẽ chặn cả cửa hàng.

**MVCC** (multi-version concurrency control) làm khác: sửa một hàng nghĩa là **thêm phiên bản mới**, phiên bản cũ vẫn nằm đó. Mỗi phiên bản ghi lại giao dịch nào tạo ra nó và giao dịch nào thay thế nó.

## Ảnh chụp quyết định bạn thấy gì

Khi bắt đầu, giao dịch nhận một **ảnh chụp** (snapshot): danh sách các giao dịch đã commit tính tới lúc đó. Nó thấy một phiên bản khi người tạo nằm trong ảnh chụp và người thay thế thì không. Không cần khóa để đọc.

## Ghi nhật ký trước

**WAL** (write-ahead log) là một quy tắc: ghi thay đổi vào nhật ký và đẩy nhật ký xuống đĩa **trước** khi báo commit thành công. Trang dữ liệu có thể ghi sau.

Vì sao nhanh hơn? Một giao dịch có thể sửa 10 trang rải rác. Ghi 10 nơi thì chậm, còn nhật ký chỉ nối thêm vào cuối một file.

**Checkpoint** là lúc chép các thay đổi từ bộ nhớ xuống trang dữ liệu. Sau đó phần nhật ký cũ không còn cần cho việc phục hồi.

# Ví dụ

`mvcc.py` và `wal.py` là hai mô hình nhỏ bằng Python. Sản phẩm thật phức tạp hơn nhiều, nhưng ý chính giống nhau.

## Ví dụ mẫu (I Do): báo cáo chạy trong lúc bán hàng

Quy tắc nhìn thấy chỉ vài dòng:

```python
    def read(self, key):
        for version in reversed(self.store.rows.get(key, [])):
            deleted = version.deleted_by is not None and self._sees(version.deleted_by)
            if self._sees(version.created_by) and not deleted:
                return version.value
        return None
```

`_sees(number)` đúng khi đó là chính giao dịch này, hoặc là giao dịch đã commit lúc chụp ảnh. Giờ cho báo cáo và một lần bán chạy xen kẽ (`demo_mvcc.py`):

```python
from mvcc import Store

store = Store()
setup = store.begin()
setup.write("stock", 10)
setup.commit()

report = store.begin()
print("report reads", report.read("stock"))

sale = store.begin()
sale.write("stock", 9)
print("sale reads  ", sale.read("stock"))
print("report reads", report.read("stock"))
sale.commit()
print("report reads", report.read("stock"), "(sale has committed)")
print("new transaction reads", store.begin().read("stock"))

for version in store.rows["stock"]:
    print(version)
```

```
report reads 10
sale reads   9
report reads 10
report reads 10 (sale has committed)
new transaction reads 9
Version(value=10, created_by=1, deleted_by=3)
Version(value=9, created_by=3, deleted_by=None)
```

1. Báo cáo là giao dịch 2, ảnh chụp chỉ có giao dịch 1. Nó đọc 10.
2. Lần bán là giao dịch 3. Nó thấy số 9 của chính mình, còn báo cáo vẫn thấy 10.
3. Lần bán commit. Báo cáo **vẫn** đọc 10, vì ảnh chụp đã cố định từ đầu. Đây là mức cô lập kiểu snapshot ở bài 027.
4. Giao dịch mới thấy 9.
5. Hai dòng cuối là hai phiên bản cùng tồn tại. Bản có giá trị 10 bị thay bởi giao dịch 3.

Ở mức `READ COMMITTED`, ảnh chụp được chụp lại cho từng câu lệnh, nên báo cáo sẽ thấy 9 ở lần đọc sau.

## Phục hồi sau khi sập

`demo_wal.py` chuyển tiền hai lần, lần thứ hai sập trước khi ghi `commit`:

```python
from wal import Crash, LoggedStore

store = LoggedStore()
store.memory = {"lan": 100, "minh": 50}
store.checkpoint()

store.transfer("lan", "minh", 30)
try:
    store.transfer("lan", "minh", 20, crash_before_commit=True)
except Crash:
    print("crash!")

print("disk  ", store.disk)
for record in store.log:
    print("log   ", record)

store.recover()
print("after recovery", store.memory)
```

```
crash!
disk   {'lan': 100, 'minh': 50}
log    ('set', 'lan', 70)
log    ('set', 'minh', 80)
log    ('commit',)
log    ('set', 'lan', 50)
log    ('set', 'minh', 100)
after recovery {'lan': 70, 'minh': 80}
```

- Đĩa vẫn là số cũ (100 và 50), vì chưa có checkpoint sau hai lần chuyển.
- Nhật ký có đủ lần chuyển đầu, kết thúc bằng `commit`. Phục hồi áp dụng lần này.
- Lần thứ hai có hai bản ghi `set` nhưng không có `commit`, nên bị bỏ. Tổng tiền vẫn là 150.

`COMMIT` thành công nghĩa là bản ghi `commit` đã nằm trên đĩa.

## Cả hai ý trong một file SQLite

SQLite có chế độ WAL. `sqlite_wal.py` mở hai kết nối tới cùng một file:

```python
import sqlite3
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "shop.db"
    writer = sqlite3.connect(path, isolation_level=None)
    print("journal mode:", writer.execute("PRAGMA journal_mode = WAL").fetchone()[0])
    writer.execute("CREATE TABLE stock (amount INTEGER NOT NULL)")
    writer.execute("INSERT INTO stock VALUES (10)")

    reader = sqlite3.connect(path, isolation_level=None)
    reader.execute("BEGIN")
    print("reader:", reader.execute("SELECT amount FROM stock").fetchone()[0])

    writer.execute("UPDATE stock SET amount = 9")
    print("writer committed 9")
    print("reader, same transaction:", reader.execute("SELECT amount FROM stock").fetchone()[0])
    reader.execute("COMMIT")
    print("reader, new transaction:", reader.execute("SELECT amount FROM stock").fetchone()[0])
    print("files:", sorted(p.name for p in Path(folder).iterdir()))
    reader.close()
    writer.close()
```

```
journal mode: wal
reader: 10
writer committed 9
reader, same transaction: 10
reader, new transaction: 9
files: ['shop.db', 'shop.db-shm', 'shop.db-wal']
```

Người đọc và người ghi không chặn nhau, giống mô hình ở trên. SQLite giữ các phiên bản trang mới ngay trong file `-wal`. File `-shm` là bảng tra để tìm trang trong đó. SQLite vẫn chỉ cho một người ghi tại một thời điểm.

## Cùng làm (We Do): ai thấy gì?

Hàng `price` có ba phiên bản:

| Giá trị | Tạo bởi | Thay bởi |
|---|---|---|
| 100 | 1 | 4 |
| 120 | 4 | 6 |
| 150 | 6 | |

Điền giá trị mỗi giao dịch đọc được:

```
Giao dịch 5, ảnh chụp {1, 4}:       ____
Giao dịch 7, ảnh chụp {1, 4, 5}:    ____   (6 chưa commit lúc chụp)
Giao dịch 8, ảnh chụp {1, 4, 5, 6}: ____
Giao dịch 6, ảnh chụp {1, 4}:       ____
```

Gợi ý: với mỗi dòng, hỏi hai câu. Người tạo có trong ảnh chụp không? Người thay có trong ảnh chụp không?

Đáp án: 120, 120, 150, 150. Giao dịch 6 thấy 150 vì đó là thay đổi của chính nó.

## Tự làm (You Do)

1. Trên giấy: sau khi cả bốn giao dịch ở phần Cùng làm kết thúc, những phiên bản nào xóa được?
2. Viết `sell_with_retry`: khi gặp `WriteConflict` thì bắt đầu lại với ảnh chụp mới.
3. Viết `replay(disk, log)`: trả về trạng thái sau khi phục hồi.

Lời giải bài 2 và 3 (`you_do.py`):

```python
from mvcc import Store, WriteConflict


def sell_with_retry(store, before_write=lambda: None):
    """Exercise 2: start again with a fresh snapshot after a conflict."""
    while True:
        transaction = store.begin()
        amount = transaction.read("stock")
        before_write()
        try:
            transaction.write("stock", amount - 1)
        except WriteConflict:
            store.active.remove(transaction)
            before_write = lambda: None
            continue
        transaction.commit()
        return amount - 1


def replay(disk, log):
    """Exercise 3: the state after recovery."""
    memory, pending = dict(disk), {}
    for record in log:
        if record == ("commit",):
            memory |= pending
            pending = {}
        else:
            pending[record[1]] = record[2]
    return memory


if __name__ == "__main__":
    store = Store()
    setup = store.begin()
    setup.write("stock", 10)
    setup.commit()
    print("stock:", sell_with_retry(store, before_write=lambda: sell_with_retry(store)))

    log = [("set", "a", 1), ("commit",), ("set", "a", 2), ("set", "b", 3)]
    print(replay({"a": 0, "b": 0}, log))
```

```
stock: 8
{'a': 1, 'b': 0}
```

Bài 1: xóa được 100 và 120, chỉ giữ 150. Bài 2 chen một lần bán khác vào giữa lúc đọc và ghi; nhờ thử lại nên tồn kho là 8, không phải 9.

# Lỗi hay gặp

## 1. Quên một giao dịch đang mở

`misconception_long_reader.py` mở một giao dịch rồi bỏ quên, trong khi hàng được sửa 1000 lần:

```python
from mvcc import Store

store = Store()
first = store.begin()
first.write("stock", 0)
first.commit()

forgotten = store.begin()
for amount in range(1, 1001):
    update = store.begin()
    update.write("stock", amount)
    update.commit()

print("versions:", len(store.rows["stock"]))
print("vacuum removes:", store.vacuum())
forgotten.commit()
print("vacuum after the old reader ends:", store.vacuum())
print("versions:", len(store.rows["stock"]))
```

```
versions: 1001
vacuum removes: 0
vacuum after the old reader ends: 1000
versions: 1
```

Vì sao: cơ sở dữ liệu không biết giao dịch cũ sẽ đọc gì tiếp, nên không dám dọn. Trên PostgreSQL, kết nối ở trạng thái `idle in transaction` làm bảng phình to đúng theo cách này. InnoDB cũng phải giữ undo log dài ra.

Sửa: giữ giao dịch ngắn, không gọi API ngoài trong giao dịch, đặt giới hạn thời gian như `idle_in_transaction_session_timeout` của PostgreSQL.

## 2. "Có MVCC rồi thì hai người ghi không đụng nhau"

`misconception_conflict.py` cho hai giao dịch cùng trừ kho:

```python
from mvcc import Store, WriteConflict

store = Store()
setup = store.begin()
setup.write("stock", 10)
setup.commit()

a, b = store.begin(), store.begin()
a.write("stock", a.read("stock") - 1)
a.commit()
try:
    b.write("stock", b.read("stock") - 1)
except WriteConflict as error:
    print("WriteConflict:", error)
```

```
WriteConflict: stock was changed by transaction 2
```

Vì sao: MVCC giúp người đọc và người ghi không chờ nhau. Hai người ghi cùng một hàng vẫn xung đột. Mô hình này báo lỗi ngay; PostgreSQL ở mức `REPEATABLE READ` bắt người sau chờ rồi mới báo lỗi.

Sửa: bắt lỗi và chạy lại cả giao dịch, hoặc dùng một câu `UPDATE ... SET amount = amount - 1`.

## 3. "Dữ liệu ghi thẳng vào bảng thì an toàn hơn ghi nhật ký"

Ghi thẳng vào trang mà mất điện giữa chừng thì trang có thể nửa cũ nửa mới, và không có gì để biết phải sửa thế nào. Nhật ký cho biết chính xác việc nào đã xong.

## 4. Tắt việc đẩy nhật ký xuống đĩa để chạy nhanh

Các cài đặt như `fsync = off` của PostgreSQL làm lệnh `COMMIT` trả về trước khi dữ liệu thật sự nằm trên đĩa. Tài liệu PostgreSQL cảnh báo mất điện có thể làm hỏng dữ liệu không cứu được. Chỉ dùng cho dữ liệu dựng lại được, như cơ sở dữ liệu test.

# Tóm tắt

- MVCC: sửa là thêm phiên bản; ảnh chụp quyết định giao dịch thấy phiên bản nào.
- Người đọc không chặn người ghi; hai người ghi cùng hàng vẫn xung đột.
- Phiên bản cũ phải được dọn, và giao dịch mở lâu cản việc dọn.
- WAL: nhật ký xuống đĩa trước, trang dữ liệu ghi sau.
- Phục hồi áp dụng những giao dịch có bản ghi `commit`, bỏ phần còn lại.

Bài tiếp theo: `035-sql-vs-nosql`, cùng một bài toán với ba cách tổ chức dữ liệu.
