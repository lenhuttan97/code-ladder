---
title: "Sao lưu và khôi phục: mất bao nhiêu, mất bao lâu?"
track: database/core
level: L3
prereqs:
  - tracks/database/core/L2-mid/020-migrations
status: verified
scene3d: null
sources:
  - https://sqlite.org/backup.html
  - https://sqlite.org/lang_vacuum.html
  - https://sqlite.org/howtocorrupt.html
  - https://www.postgresql.org/docs/current/continuous-archiving.html
  - https://www.postgresql.org/docs/current/backup-dump.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tính RPO và RTO của một lịch sao lưu.
2. Phân biệt sao lưu đầy đủ, sao lưu tăng dần và khôi phục theo thời điểm.
3. Sao lưu một cơ sở dữ liệu SQLite đang chạy mà không mất dữ liệu đã chốt.
4. Viết bước khôi phục thử, có kiểm tra tự động.

# Giải thích

Bài 020 dạy đổi lược đồ an toàn. Nhưng một lệnh `DELETE` nhầm, một ổ đĩa hỏng hay một migration sai vẫn có thể
xóa dữ liệu đã `COMMIT`. Lúc đó chỉ còn bản sao lưu.

## Hai con số phải chốt trước

- **RPO** (recovery point objective): chấp nhận mất tối đa **bao nhiêu dữ liệu**, tính bằng thời gian.
- **RTO** (recovery time objective): chấp nhận ngừng hoạt động tối đa **bao lâu**.

Sao lưu mỗi ngày một lần lúc 0 giờ, máy hỏng lúc 23 giờ 59: mất gần 24 giờ dữ liệu. Nếu công ty chỉ chịu được
mất 15 phút thì lịch này không đạt, dù bản sao lưu hoàn hảo.

Hai con số này do bên kinh doanh quyết định. Kỹ thuật cho biết mỗi mức tốn bao nhiêu.

## Ba cách giữ dữ liệu

| Cách | Lưu gì | Khôi phục cần gì |
|---|---|---|
| **Đầy đủ** (full) | Toàn bộ | Chỉ bản đó |
| **Tăng dần** (incremental) | Phần đổi từ bản trước | Bản đầy đủ gần nhất và **mọi** bản tăng dần sau nó |
| **Theo thời điểm** (point-in-time recovery, PITR) | Bản đầy đủ cộng nhật ký thay đổi liên tục | Bản đầy đủ, rồi chạy lại nhật ký tới đúng lúc cần |

PostgreSQL làm PITR bằng cách lưu trữ liên tục **WAL**, nhật ký ghi trước mọi thay đổi.

## Bản sao lưu chưa khôi phục thử thì chưa đáng tin

File có thể hỏng, thiếu, hoặc rỗng vì script lỗi từ tháng trước. Cách duy nhất để biết là khôi phục nó ra một nơi
khác rồi kiểm tra.

# Ví dụ

Cơ sở dữ liệu đang chạy có 3 đơn, mỗi đơn 100 (`shop_db.py`):

```python
"""Create the live database used by every example."""
import os
import sqlite3


def create(folder, order_count=3):
    path = os.path.join(folder, "live.db")
    conn = sqlite3.connect(path)
    conn.execute("PRAGMA journal_mode = WAL")
    with conn:
        conn.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, total INTEGER NOT NULL)")
        conn.executemany("INSERT INTO orders (total) VALUES (?)", [(100,)] * order_count)
    return path, conn


def summary(conn):
    """Return (number of orders, sum of totals)."""
    return conn.execute("SELECT COUNT(*), COALESCE(SUM(total), 0) FROM orders").fetchone()
```

## Ví dụ mẫu (I Do)

### Sao lưu đầy đủ và khôi phục thử

`full_backup.py` sao lưu, để dữ liệu thật thay đổi tiếp, rồi khôi phục ra file khác:

```python
"""Take a full backup, then prove that it can be restored."""
import os
import shutil
import sqlite3
import tempfile

from shop_db import create, summary


def take_backup(source, target_path):
    """Copy a live database and return the summary the copy must have."""
    target = sqlite3.connect(target_path)
    try:
        source.backup(target)
        return summary(target)
    finally:
        target.close()


def restore_and_check(backup_path, restored_path, expected):
    """Restore into a new file. Raise when the result cannot be trusted."""
    shutil.copyfile(backup_path, restored_path)
    conn = sqlite3.connect(restored_path)
    try:
        health = conn.execute("PRAGMA integrity_check").fetchone()[0]
        if health != "ok":
            raise RuntimeError(f"damaged backup: {health}")
        if summary(conn) != expected:
            raise RuntimeError(f"expected {expected}, restored {summary(conn)}")
    finally:
        conn.close()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        _, live = create(folder)
        backup_path = os.path.join(folder, "backup.db")
        expected = take_backup(live, backup_path)
        print("backup holds:", expected)

        with live:
            live.execute("INSERT INTO orders (total) VALUES (999)")
            live.execute("DELETE FROM orders WHERE id = 1")
        print("live now   :", summary(live))

        restore_and_check(backup_path, os.path.join(folder, "restored.db"), expected)
        print("restore test: ok")
        live.close()
```

```
backup holds: (3, 300)
live now   : (3, 1199)
restore test: ok
```

Lý do của từng bước:

- `source.backup(target)` dùng API sao lưu của SQLite. Nó chép đúng cả khi có kết nối khác đang ghi.
- `take_backup` trả về số đơn và tổng tiền **của bản sao**. Đó là con số để đối chiếu về sau.
- `restore_and_check` ghi ra file **mới**. Khôi phục thử đè lên dữ liệu thật là tự gây sự cố.
- `integrity_check` bắt file hỏng, còn `summary` bắt file lành lặn nhưng sai nội dung. Cần cả hai.

Sau sự cố, bản khôi phục có tổng 300. Đơn 999 tạo sau lúc sao lưu đã mất: đó chính là RPO nhìn từ phía dữ liệu.

### Khôi phục theo thời điểm

Lúc 10:05 có người chạy `DELETE FROM orders` quên `WHERE`. `point_in_time.py` mô phỏng PITR bằng một bản đầy đủ và
một nhật ký có giờ:

```python
"""Point-in-time recovery: full backup + change log, replayed up to a chosen moment."""
import sqlite3

from shop_db import summary

FULL_BACKUP_AT = "00:00"
CHANGE_LOG = [
    ("09:10", "INSERT INTO orders (total) VALUES (200)"),
    ("09:40", "INSERT INTO orders (total) VALUES (300)"),
    ("10:05", "DELETE FROM orders"),
    ("10:20", "INSERT INTO orders (total) VALUES (50)"),
]


def full_backup():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, total INTEGER NOT NULL)")
    conn.execute("INSERT INTO orders (total) VALUES (100)")
    conn.commit()
    return conn


def recover(until):
    """Replay every logged change made at or before `until`."""
    conn = full_backup()
    with conn:
        for time, statement in CHANGE_LOG:
            if time <= until:
                conn.execute(statement)
    return conn


if __name__ == "__main__":
    for until in (FULL_BACKUP_AT, "10:04", "23:59"):
        print(until, summary(recover(until)))
```

```
00:00 (1, 100)
10:04 (3, 600)
23:59 (1, 50)
```

- Chỉ dùng bản đầy đủ lúc 00:00: còn 1 đơn, mất cả buổi sáng.
- Chạy lại nhật ký tới 10:04: có đủ 3 đơn ngay trước lệnh xóa.
- Chạy hết nhật ký: lệnh xóa cũng được chạy lại, và ta quay về đúng sự cố.

PITR vì thế cần biết **giờ xảy ra sai sót**. Đổi lại, đơn tạo lúc 10:20 phải được cứu riêng.

## Cùng làm (We Do): cần những file nào?

Lịch tuần: Chủ nhật đầy đủ, thứ Hai và thứ Ba tăng dần, thứ Tư đầy đủ, thứ Năm tăng dần. Điền chỗ trống để hàm trả
về các bản cần dùng, theo thứ tự khôi phục:

```python
def restore_chain(backups, day):
    days = [name for name, _ in backups]
    chain = []
    for name, kind in reversed(backups[: days.index(day) + 1]):
        chain.append(____)
        if kind == ____:
            return chain[____]
    raise ValueError("no full backup before this day")
```

Gợi ý: đi lùi từ ngày cần khôi phục. Gặp loại bản nào thì được dừng, và lúc khôi phục phải chạy bản nào trước?

Đáp án (`we_do_restore_chain.py`):

```python
def restore_chain(backups, day):
    days = [name for name, _ in backups]
    chain = []
    for name, kind in reversed(backups[: days.index(day) + 1]):
        chain.append(name)
        if kind == "full":
            return chain[::-1]
    raise ValueError("no full backup before this day")
```

```
['sun', 'mon', 'tue']
['wed', 'thu']
```

Muốn về thứ Ba thì cần ba file. Hỏng file thứ Hai là mất luôn thứ Ba. Chuỗi tăng dần càng dài thì càng tiết kiệm chỗ,
nhưng càng dễ đứt và khôi phục càng lâu.

## Tự làm (You Do)

Lời giải nằm trong `code/you_do.py`, và `test_backup.py` kiểm tra chúng.

1. `worst_case(backup_every_min, restore_steps_min)`: sao lưu mỗi 60 phút; khôi phục gồm tải file 10 phút, nạp 25
   phút, kiểm tra 5 phút. Trường hợp xấu nhất mất bao nhiêu phút dữ liệu và ngừng bao lâu?
2. `backup_with_vacuum(conn, target_path)`: dùng `VACUUM INTO` để sao lưu, sao cho nếu đứt giữa chừng thì bản sao lưu
   cũ vẫn còn nguyên.
3. `to_delete(names, keep)`: tên file là ngày; trả về các bản cũ cần xóa, giữ lại `keep` bản mới nhất. Chuyện gì xảy ra
   với `keep = 0`?

Lời giải:

```python
"""Solutions for the exercises."""
import os


def worst_case(backup_every_min, restore_steps_min):
    """Exercise 1: return (minutes of data lost, minutes offline) in the worst case."""
    return backup_every_min, sum(restore_steps_min)


def backup_with_vacuum(conn, target_path):
    """Exercise 2: VACUUM INTO writes a compact copy; it refuses to overwrite a file with data."""
    partial = target_path + ".partial"
    if os.path.exists(partial):
        os.remove(partial)
    conn.execute("VACUUM INTO ?", (partial,))
    os.replace(partial, target_path)


def to_delete(names, keep):
    """Exercise 3: names are ISO dates; keep the newest `keep` backups, never delete all."""
    if keep < 1:
        raise ValueError("keep at least one backup")
    return sorted(names)[:-keep]
```

Bài 1 cho `(60, 40)`. Bài 3 phải chặn `keep = 0`, vì xóa sạch bản sao lưu không bao giờ là điều người ta muốn.

# Lỗi hay gặp

## 1. Chép file `.db` bằng `cp` khi đang chạy

`misconception_copy_file.py` ghi thêm một đơn 999, `COMMIT`, rồi chép file:

```python
"""Copying only the main file of a live WAL database misses committed rows."""
import os
import shutil
import sqlite3
import tempfile

from shop_db import create, summary

with tempfile.TemporaryDirectory() as folder:
    path, live = create(folder)
    live.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    with live:
        live.execute("INSERT INTO orders (total) VALUES (999)")
    print("live :", summary(live))
    print("files:", sorted(os.listdir(folder)))

    copy_path = os.path.join(folder, "copy.db")
    shutil.copyfile(path, copy_path)
    copy = sqlite3.connect(copy_path)
    print("copy :", summary(copy), copy.execute("PRAGMA integrity_check").fetchone()[0])
    copy.close()
    live.close()
```

```
live : (4, 1299)
files: ['live.db', 'live.db-shm', 'live.db-wal']
copy : (3, 300) ok
```

Bản sao thiếu đơn 999, mà `integrity_check` vẫn báo `ok`.

Vì sao: ở chế độ WAL, thay đổi mới nằm trong `live.db-wal`, chưa vào file chính. Nếu chép đúng lúc file chính đang được
ghi thì bản sao còn có thể hỏng hẳn. PostgreSQL và MySQL cũng vậy: không chép thư mục dữ liệu của máy chủ đang chạy như
chép file thường.

Sửa: dùng công cụ của hệ. SQLite có `backup()` và `VACUUM INTO`; PostgreSQL có `pg_dump` và `pg_basebackup`.

## 2. Để bản sao lưu trên cùng máy

Ổ đĩa hỏng hoặc máy bị mã độc mã hóa thì mất cả dữ liệu lẫn bản sao.

Sửa: giữ ít nhất một bản ở nơi khác, với tài khoản mà máy chủ chính không có quyền xóa. Bản sao lưu chứa dữ liệu khách
hàng, nên cũng phải mã hóa và giới hạn người đọc.

## 3. Chỉ kiểm tra "script chạy không lỗi"

Script báo thành công không có nghĩa là file dùng được. Lỗi số 1 ở trên không hề có thông báo lỗi.

Sửa: định kỳ chạy `restore_and_check`, đo thời gian và so với RTO.

# Tóm tắt

- RPO là lượng dữ liệu chấp nhận mất; RTO là thời gian chấp nhận ngừng.
- Bản tăng dần cần cả chuỗi từ bản đầy đủ gần nhất.
- PITR chạy lại nhật ký và dừng ngay trước sai sót.
- Không chép file của cơ sở dữ liệu đang chạy bằng `cp`.
- Khôi phục thử ra nơi khác, kiểm tra cả độ lành lặn lẫn nội dung.

Bài tiếp theo: `031-replication-concepts`, giữ một bản sao sống để chuyển sang khi máy chính hỏng.
