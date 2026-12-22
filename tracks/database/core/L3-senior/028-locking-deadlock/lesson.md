---
title: "Khóa và deadlock: khi hai giao dịch chờ nhau"
track: database/core
level: L3
prereqs:
  - tracks/database/core/L3-senior/027-isolation-levels
status: verified
scene3d: null
sources:
  - https://www.postgresql.org/docs/current/explicit-locking.html
  - https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlock-detection.html
  - https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlocks-handling.html
  - https://sqlite.org/lockingv3.html
  - https://sqlite.org/wal.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt khóa hàng và khóa bảng, và nói ai phải chờ ai.
2. Tái hiện một deadlock và vẽ vòng chờ của nó.
3. Loại bỏ deadlock bằng cách khóa theo một thứ tự cố định.
4. Viết hàm thử lại có giới hạn cho giao dịch bị hủy vì khóa.

# Giải thích

Bài 027 cho thấy người đọc có thể dùng ảnh chụp và không phải chờ. Hai người **ghi** cùng một chỗ thì
khác: một người phải đợi. Cơ chế bắt đợi là khóa.

## Khóa

**Khóa** (lock) là quyền tạm thời trên một phần dữ liệu. Giao dịch lấy khóa khi ghi và giữ tới khi
`COMMIT` hoặc `ROLLBACK`. Người khác muốn khóa đó phải chờ.

Vì khóa được giữ tới **cuối giao dịch**, giao dịch càng dài thì người khác càng chờ lâu.

## Khóa hàng, khóa bảng, khóa file

| Phạm vi | Ví dụ | Ảnh hưởng |
|---|---|---|
| Hàng | `UPDATE accounts ... WHERE id = 1` trên PostgreSQL, MySQL (InnoDB) | Chỉ chặn người ghi cùng hàng |
| Bảng | `ALTER TABLE` trên PostgreSQL thường lấy khóa `ACCESS EXCLUSIVE` | Chặn cả người đọc bảng đó |
| Cả file | Mọi lệnh ghi trên SQLite | Mỗi lúc chỉ có một người ghi |

Trong PostgreSQL, khóa hàng không chặn `SELECT` thường. Muốn "đọc và giữ chỗ" để lát nữa sửa, dùng
`SELECT ... FOR UPDATE`; SQLite không có cú pháp này.

## Deadlock

A giữ khóa 1 và chờ khóa 2. B giữ khóa 2 và chờ khóa 1. Không ai buông trước, nên chờ mãi. Đó là
**deadlock**:

```
A ──chờ khóa của──▶ B
▲                   │
└───chờ khóa của────┘
```

PostgreSQL và MySQL tự tìm ra vòng này rồi hủy một giao dịch để giao dịch kia đi tiếp. Giao dịch bị hủy
nhận lỗi, và ứng dụng phải chạy lại nó.

# Ví dụ

SQLite khóa cả file, nên hai hàng trong một file không tạo được deadlock kiểu này. Ta để tài khoản Lan và
Minh ở **hai file**, mỗi file đóng vai một hàng (`bank_db.py`):

```python
"""Two account files. SQLite locks a whole file, so each file plays the role of one row."""
import os
import sqlite3


def create(folder):
    for name in ("lan", "minh"):
        conn = sqlite3.connect(os.path.join(folder, f"{name}.db"))
        conn.executescript("""
            PRAGMA journal_mode = WAL;
            CREATE TABLE account (balance INTEGER NOT NULL CHECK (balance >= 0));
            INSERT INTO account VALUES (500);
        """)
        conn.close()


def connect(folder, timeout):
    """timeout: how many seconds a statement waits for a lock before it fails."""
    conn = sqlite3.connect(":memory:", isolation_level=None, timeout=timeout)
    for name in ("lan", "minh"):
        conn.execute(f"ATTACH ? AS {name}", (os.path.join(folder, f"{name}.db"),))
    return conn


def add(conn, name, amount):
    conn.execute(f"UPDATE {name}.account SET balance = balance + ?", (amount,))


def balances(folder):
    conn = connect(folder, timeout=1)
    result = {n: conn.execute(f"SELECT balance FROM {n}.account").fetchone()[0] for n in ("lan", "minh")}
    conn.close()
    return result
```

`timeout` là số giây một lệnh chịu chờ khóa trước khi báo lỗi.

## Ví dụ mẫu (I Do)

### Ai phải chờ?

A đang trừ tiền của Lan và chưa `COMMIT` (`lock_wait.py`):

```python
"""A second writer waits for the lock; a reader does not."""
import sqlite3
import tempfile

from bank_db import add, connect, create

with tempfile.TemporaryDirectory() as folder:
    create(folder)
    a, b = connect(folder, timeout=0.1), connect(folder, timeout=0.1)
    a.execute("BEGIN")
    add(a, "lan", -100)
    print("B reads lan:", b.execute("SELECT balance FROM lan.account").fetchone()[0])
    add(b, "minh", 1)
    print("B writes minh: ok")
    try:
        add(b, "lan", 1)
    except sqlite3.OperationalError as error:
        print("B writes lan:", error)
    a.execute("COMMIT")
    add(b, "lan", 1)
    print("after A commits, B writes lan: ok")
    a.close()
    b.close()
```

```
B reads lan: 500
B writes minh: ok
B writes lan: database is locked
after A commits, B writes lan: ok
```

- B đọc Lan được ngay, và thấy 500 là số đã chốt.
- B ghi Minh được, vì đó là khóa khác.
- B ghi Lan phải chờ, hết 0.1 giây thì báo `database is locked`.
- A chốt xong, khóa được trả, B ghi được.

### Tạo deadlock

Hai lần chuyển tiền ngược chiều, mỗi bên trừ tài khoản nguồn trước (`broken_deadlock.py`). `Barrier` bắt
hai bên cùng giữ một khóa rồi mới xin khóa thứ hai, để lần nào chạy cũng gặp deadlock:

```python
def transfer(folder, source, target, amount, both_hold_one, timeout, log):
    conn = connect(folder, timeout)
    conn.execute("BEGIN")
    try:
        add(conn, source, -amount)
        both_hold_one.wait()
        add(conn, target, amount)
        conn.execute("COMMIT")
        log.append(f"{source} -> {target}: committed")
    except sqlite3.OperationalError as error:
        conn.execute("ROLLBACK")
        log.append(f"{source} -> {target}: {error}, rolled back")
    finally:
        conn.close()
```

```
lan -> minh: database is locked, rolled back
minh -> lan: committed
{'lan': 550, 'minh': 450}
```

SQLite không dò vòng chờ giữa các file; nó chỉ hết giờ. Bên có `timeout` 0.3 giây bỏ cuộc và `ROLLBACK`,
trả lại khóa của Lan, nhờ vậy bên kia chạy xong. Tổng tiền vẫn là 1000.

### Phá vòng chờ bằng thứ tự

Vòng chỉ hình thành khi hai bên lấy khóa **ngược thứ tự**. Nếu ai cũng khóa Lan trước rồi mới tới Minh, thì
người đến sau dừng ngay ở khóa đầu, khi tay chưa giữ gì (`ordered.py`):

```python
def transfer(folder, source, target, amount):
    changes = {source: -amount, target: amount}
    conn = connect(folder, timeout=30)
    conn.execute("BEGIN")
    try:
        for name in sorted(changes):
            add(conn, name, changes[name])
        conn.execute("COMMIT")
    except Exception:
        conn.execute("ROLLBACK")
        raise
    finally:
        conn.close()
```

```
errors: 0
{'lan': 450, 'minh': 550}
```

100 lần chuyển ngược chiều nhau, không lỗi nào. Lan mất 2 × 50 và nhận 1 × 50, còn 450. Dòng quyết định là
`for name in sorted(changes)`. Với tài khoản có `id`, hãy khóa theo `id` tăng dần.

Cùng ý đó trên PostgreSQL và MySQL (đoạn này không chạy trong bài):

```sql
BEGIN;
SELECT id FROM accounts WHERE id IN (1, 2) ORDER BY id FOR UPDATE;
UPDATE accounts SET balance = balance - 200 WHERE id = 2;
UPDATE accounts SET balance = balance + 200 WHERE id = 1;
COMMIT;
```

## Cùng làm (We Do): tìm vòng chờ

Bảng `waits_for` ghi ai đang chờ ai. Điền chỗ trống để hàm trả về các giao dịch tạo thành vòng:

```python
def find_cycle(waits_for):
    for start in waits_for:
        path = [start]
        while path[-1] in waits_for:
            following = waits_for[____]
            if following in ____:
                return path[path.index(following):]
            path.append(____)
    return []
```

Gợi ý: đi theo mũi tên từ người cuối cùng của đường đi. Dấu hiệu nào cho biết ta đã quay lại chỗ cũ?

Đáp án (`we_do_cycle.py`):

```python
def find_cycle(waits_for):
    for start in waits_for:
        path = [start]
        while path[-1] in waits_for:
            following = waits_for[path[-1]]
            if following in path:
                return path[path.index(following):]
            path.append(following)
    return []
```

```
[]
['T1', 'T2', 'T3']
['T1', 'T2']
```

Ở dòng cuối, T4 cũng bị kẹt nhưng không nằm trong vòng. Hủy T4 không giải quyết được gì; phải hủy T1
hoặc T2.

## Tự làm (You Do)

1. Trong `lock_wait.py`, chuyển `a.execute("COMMIT")` lên trước khối `try`. Dòng nào của output thay đổi?
2. Vẽ vòng chờ cho ba giao dịch: T1 khóa A rồi xin B, T2 khóa B rồi xin C, T3 khóa C rồi xin A. Đổi thứ tự
   của **một** giao dịch để hết vòng.
3. Viết `with_retry(work, attempts)` chạy lại `work` khi gặp lỗi bận khóa, tối đa `attempts` lần, mỗi lần
   nghỉ lâu hơn một chút. Lỗi khác phải được báo ngay. `test_locking.py` kiểm tra hàm này.

Lời giải bài 1: `B writes lan: database is locked` biến mất và không có gì in ra thay nó, vì lệnh ghi
thành công.

Lời giải bài 2: T3 khóa A trước rồi mới tới C. Khi đó cả ba đều đi theo thứ tự A, B, C.

Lời giải bài 3 (`you_do_retry.py`):

```python
"""Run a transaction again when it lost a lock conflict."""
import random
import sqlite3
import time


def with_retry(work, attempts=4, base_delay=0.01, sleep=time.sleep):
    """work() must run one whole transaction and roll it back on error."""
    for attempt in range(1, attempts + 1):
        try:
            return work()
        except sqlite3.OperationalError as error:
            busy = error.sqlite_errorcode & 0xFF == sqlite3.SQLITE_BUSY
            if not busy or attempt == attempts:
                raise
            sleep(random.uniform(0, base_delay * 2 ** attempt))
```

Thời gian nghỉ có phần ngẫu nhiên để hai giao dịch vừa đụng nhau không cùng quay lại một lúc.

# Lỗi hay gặp

## 1. Khóa theo thứ tự của người dùng

`broken_deadlock.py` trừ nguồn trước, cộng đích sau. Đọc riêng một lần chuyển thì hoàn toàn hợp lý, nên lỗi
này hay lọt qua review và chỉ lộ khi có hai người chuyển ngược chiều.

Sửa: sắp thứ tự khóa theo một khóa cố định, không theo vai trò nguồn hay đích.

## 2. Tăng `timeout` để "sửa" deadlock

Chờ lâu hơn không phá được vòng: hai bên vẫn chờ nhau, chỉ là người dùng nhận lỗi muộn hơn. `timeout` dài chỉ
có ích khi người giữ khóa sắp xong.

Sửa: thứ tự khóa để tránh vòng, giao dịch ngắn để giảm chờ, thử lại cho trường hợp còn sót.

## 3. Gọi mạng khi đang giữ khóa

```python
conn.execute("BEGIN")
add(conn, "lan", -100)
send_email()          # 2 seconds, or 30 when the mail server is slow
conn.execute("COMMIT")
```

Vì sao: khóa của Lan bị giữ suốt thời gian gửi thư. Mọi người ghi vào Lan đều phải chờ một máy chủ thư.

Sửa: `COMMIT` trước, gửi thư sau. Nếu thư bắt buộc phải gửi, ghi một dòng "cần gửi" trong cùng giao dịch và
để tiến trình khác xử lý.

## 4. Chỉ chạy lại câu lệnh bị lỗi

Khi deadlock, PostgreSQL và MySQL hủy **cả giao dịch**. Chạy lại riêng câu lệnh cuối thì phần trừ tiền
trước đó đã mất, chỉ còn phần cộng.

Sửa: thử lại từ `BEGIN`, như `with_retry` yêu cầu `work` là một giao dịch trọn vẹn.

# Tóm tắt

- Khóa ghi được giữ tới hết giao dịch, nên giao dịch cần ngắn.
- PostgreSQL và MySQL khóa theo hàng; SQLite cho một người ghi trên mỗi file.
- Deadlock là một vòng chờ. PostgreSQL và MySQL tự hủy một bên để phá vòng.
- Luôn khóa theo cùng một thứ tự thì vòng không hình thành.
- Vẫn cần thử lại cả giao dịch, có giới hạn và có nghỉ.

Bài tiếp theo: `029-n-plus-one`, một trang web chạy hàng trăm truy vấn mà code nhìn vẫn bình thường.
