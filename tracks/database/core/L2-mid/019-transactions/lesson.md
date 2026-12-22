---
title: "Giao dịch và ACID: tất cả hoặc không gì cả"
track: database/core
level: L2
prereqs:
  - tracks/database/core/L2-mid/017-normalization
status: verified
scene3d: null
sources:
  - https://sqlite.org/lang_transaction.html  # BEGIN, COMMIT, ROLLBACK, errors inside a transaction
  - https://sqlite.org/atomiccommit.html
  - https://www.postgresql.org/docs/current/tutorial-transactions.html
  - https://dev.mysql.com/doc/refman/8.4/en/innodb-autocommit-commit-rollback.html
  - https://docs.python.org/3/library/sqlite3.html#sqlite3-controlling-transactions
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Gộp nhiều lệnh ghi thành một giao dịch bằng `BEGIN`, `COMMIT`, `ROLLBACK`.
2. Giải thích bốn chữ A, C, I, D bằng ví dụ chuyển tiền.
3. Viết một hàm chuyển tiền trong Python tự hủy mọi thay đổi khi có lỗi.
4. Sửa đoạn code `COMMIT` sau khi một lệnh ở giữa đã thất bại.

# Giải thích

Bài 017 tách dữ liệu ra nhiều bảng, nên một việc của người dùng thường cần nhiều lệnh ghi.
Chuyển 200 từ Lan sang Minh cần hai lệnh:

1. trừ 200 của Lan;
2. cộng 200 cho Minh.

Nếu máy mất điện giữa hai lệnh thì 200 biến mất. Ta cần cách nói với cơ sở dữ liệu: hai lệnh
này là **một việc**.

## Giao dịch

**Giao dịch** (transaction) là nhóm lệnh được xử lý như một khối:

- `BEGIN` mở giao dịch.
- `COMMIT` chốt: mọi thay đổi được lưu.
- `ROLLBACK` hủy: mọi thay đổi từ `BEGIN` biến mất.

Khi bạn không viết `BEGIN`, mỗi lệnh tự là một giao dịch riêng và được chốt ngay. Chế độ đó
gọi là **autocommit**, và là mặc định của SQLite, PostgreSQL lẫn MySQL.

## ACID

| Chữ | Nghĩa | Trong ví dụ chuyển tiền |
|---|---|---|
| **A**tomicity, nguyên tử | Làm hết hoặc không làm gì | Không có chuyện trừ của Lan mà chưa cộng cho Minh |
| **C**onsistency, nhất quán | Ràng buộc luôn đúng sau khi chốt | `CHECK (balance >= 0)` không bao giờ bị vi phạm |
| **I**solation, cô lập | Giao dịch chạy cùng lúc không thấy việc dở dang của nhau | Người khác không đọc được lúc 200 "đang bay" |
| **D**urability, bền vững | Đã chốt thì không mất | Mất điện ngay sau `COMMIT`, số dư mới vẫn còn |

Chữ C cần bạn góp sức: cơ sở dữ liệu chỉ giữ những quy tắc bạn đã khai báo. Quên
`CHECK (balance >= 0)` thì số dư âm vẫn được chốt bình thường. Chữ I có nhiều mức, và bài 027
sẽ đi sâu.

# Ví dụ

Mọi ví dụ bắt đầu từ hai tài khoản (`setup.sql`):

```sql
CREATE TABLE accounts (
    id INTEGER PRIMARY KEY,
    owner TEXT NOT NULL,
    balance INTEGER NOT NULL CHECK (balance >= 0)
);
INSERT INTO accounts VALUES (1, 'Lan', 500), (2, 'Minh', 100);
```

## Ví dụ mẫu (I Do): chốt và hủy

Chuyển 200 từ Lan sang Minh (`demo.sql`):

```sql
BEGIN;
UPDATE accounts SET balance = balance - 200 WHERE id = 1;
UPDATE accounts SET balance = balance + 200 WHERE id = 2;
COMMIT;

SELECT owner, balance FROM accounts;
```

```
-- owner | balance
Lan | 300
Minh | 300
```

Tổng vẫn là 600, đúng như trước khi chuyển. Kiểm tra tổng là cách nhanh để phát hiện tiền bị
mất hoặc tự sinh ra.

Giờ hủy giữa chừng (`rollback.sql`):

```sql
BEGIN;
UPDATE accounts SET balance = balance - 200 WHERE id = 1;
SELECT owner, balance FROM accounts;
ROLLBACK;

SELECT owner, balance FROM accounts;
```

```
-- owner | balance
Lan | 300
Minh | 100
-- owner | balance
Lan | 500
Minh | 100
```

Lần `SELECT` đầu nằm **trong** giao dịch nên thấy số mới của chính mình. Sau `ROLLBACK`, Lan
trở lại 500.

## Từ SQL sang code: hàm chuyển tiền

Người dùng không gõ `ROLLBACK`; chương trình phải tự làm khi có lỗi (`transfer.py`):

```python
"""Transfer money so that both updates happen, or neither does."""
import sqlite3


def open_bank():
    # isolation_level=None: only our own BEGIN starts a transaction.
    conn = sqlite3.connect(":memory:", isolation_level=None)
    with open("setup.sql", encoding="utf-8") as f:
        conn.executescript(f.read())
    return conn


def transfer(conn, from_id, to_id, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    conn.execute("BEGIN IMMEDIATE")
    try:
        for account_id, change in ((to_id, amount), (from_id, -amount)):
            cursor = conn.execute(
                "UPDATE accounts SET balance = balance + ? WHERE id = ?", (change, account_id)
            )
            if cursor.rowcount != 1:
                raise LookupError(f"account {account_id} not found")
        conn.execute("COMMIT")
    except Exception:
        conn.execute("ROLLBACK")
        raise


def balances(conn):
    return [row[0] for row in conn.execute("SELECT balance FROM accounts ORDER BY id")]


if __name__ == "__main__":
    bank = open_bank()
    transfer(bank, 1, 2, 200)
    print("after 200:", balances(bank))
    for args in ((1, 2, 9999), (1, 99, 50)):
        try:
            transfer(bank, *args)
        except (sqlite3.IntegrityError, LookupError) as error:
            print("rejected:", error)
        print("balances:", balances(bank))
```

Lý do của từng quyết định:

- `COMMIT` là lệnh cuối trong `try`. Bất kỳ lỗi nào trước đó đều dẫn tới `ROLLBACK`.
- Hàm `raise` lại lỗi sau khi hủy, để nơi gọi biết việc chuyển tiền không thành.
- `rowcount != 1` bắt trường hợp tài khoản không tồn tại. `UPDATE` không khớp hàng nào vẫn
  được tính là thành công, nên phải tự kiểm tra.
- `BEGIN IMMEDIATE` là cú pháp riêng của SQLite, giành quyền ghi ngay từ đầu.
- Đoạn này cộng tiền trước, trừ tiền sau, để bạn thấy lệnh cộng cũng bị hủy khi lệnh trừ hỏng.

```
after 200: [300, 300]
rejected: CHECK constraint failed: balance >= 0
balances: [300, 300]
rejected: account 99 not found
balances: [300, 300]
```

Hai lần sau thất bại, số dư giữ nguyên. `test_transfer.py` kiểm tra đúng các trường hợp này.

## Cùng làm (We Do): đặt hàng và trừ kho

Đặt 3 sản phẩm phải vừa tạo đơn, vừa trừ kho. Điền chỗ trống:

```sql
____;
INSERT INTO orders VALUES (1, 1, 3);
UPDATE products SET stock = ____ WHERE id = 1;
____;
```

Gợi ý: nếu kho chỉ còn 2, ràng buộc nào sẽ chặn lại, và khi đó đơn hàng có được phép tồn tại
không?

Đáp án (`we_do.sql`):

```sql
CREATE TABLE products (id INTEGER PRIMARY KEY, stock INTEGER NOT NULL CHECK (stock >= 0));
CREATE TABLE orders (id INTEGER PRIMARY KEY, product_id INTEGER NOT NULL, quantity INTEGER NOT NULL);
INSERT INTO products VALUES (1, 10);

BEGIN;
INSERT INTO orders VALUES (1, 1, 3);
UPDATE products SET stock = stock - 3 WHERE id = 1;
COMMIT;

SELECT products.stock, orders.quantity
FROM orders
JOIN products ON products.id = orders.product_id;
```

```
-- stock | quantity
7 | 3
```

Nếu kho không đủ, `CHECK (stock >= 0)` làm lệnh `UPDATE` lỗi, và chương trình phải `ROLLBACK`
để đơn vừa tạo cũng biến mất.

## Tự làm (You Do)

Lời giải nằm trong `code/`.

1. `you_do_1.sql`: mở giao dịch, xóa hết tài khoản, đếm số hàng, hủy, rồi đếm lại. Đoán hai
   con số trước khi chạy.
2. `you_do_2.sql`: thêm bảng `transfers` lưu lịch sử. Chuyển 100 từ Lan sang Minh sao cho lịch
   sử và số dư không bao giờ lệch nhau.
3. Trong `transfer.py`, bỏ `try/except` và chuyển 9999, rồi gọi tiếp `transfer(bank, 1, 2, 50)`.
   Lỗi gì xuất hiện? Đối chiếu với mục "Lỗi hay gặp" số 2.

Kết quả đúng của bài 1:

```
-- inside
0
-- after_rollback
2
```

# Lỗi hay gặp

## 1. Có lỗi ở giữa mà vẫn `COMMIT`

`broken_commit_after_error.sql` chuyển 900 trong khi Lan chỉ có 500:

```sql
BEGIN;
UPDATE accounts SET balance = balance + 900 WHERE id = 2;
UPDATE accounts SET balance = balance - 900 WHERE id = 1;
COMMIT;

SELECT owner, balance FROM accounts;
```

```
ERROR: CHECK constraint failed: balance >= 0
-- owner | balance
Lan | 500
Minh | 1000
```

Lan vẫn còn 500 mà Minh có 1000: 900 tự sinh ra.

Vì sao: trong SQLite, lỗi ràng buộc chỉ hủy **lệnh bị lỗi**. Giao dịch vẫn mở, và `COMMIT`
chốt những lệnh đã thành công. MySQL (InnoDB) cũng giữ giao dịch mở sau lỗi loại này. PostgreSQL
thì khác: sau một lỗi, giao dịch bị khóa và chỉ còn cách hủy.

Sửa: gặp lỗi thì `ROLLBACK`, như trong `transfer.py`. Làm vậy đúng trên cả ba hệ.

## 2. Mở giao dịch trong giao dịch

`broken_nested_begin.sql` gọi `BEGIN` hai lần:

```
ERROR: cannot start a transaction within a transaction
```

Vì sao: giao dịch trước chưa kết thúc. Nguyên nhân thường gặp là một nhánh lỗi thoát ra mà
quên `ROLLBACK`. MySQL không báo lỗi ở đây mà âm thầm `COMMIT` giao dịch cũ, càng khó phát hiện.

Sửa: mọi đường ra khỏi hàm đều phải qua `COMMIT` hoặc `ROLLBACK`.

## 3. Tưởng `ROLLBACK` hủy được cả thứ đã `COMMIT`

`broken_rollback_after_commit.sql` xóa Minh, chốt, rồi mới muốn hủy:

```sql
BEGIN;
DELETE FROM accounts WHERE id = 2;
COMMIT;
ROLLBACK;
SELECT owner, balance FROM accounts;
```

```
ERROR: cannot rollback - no transaction is active
-- owner | balance
Lan | 500
```

Vì sao: `COMMIT` đã kết thúc giao dịch. Đó chính là chữ D trong ACID.

Sửa: kiểm tra bằng `SELECT` trước khi `COMMIT`. Đã chốt rồi thì chỉ còn cách ghi một thay đổi
bù, hoặc khôi phục từ bản sao lưu.

# Tóm tắt

- Giao dịch gộp nhiều lệnh thành một việc: `COMMIT` để chốt, `ROLLBACK` để hủy.
- ACID: nguyên tử, nhất quán, cô lập, bền vững.
- Ràng buộc như `CHECK` là cách bạn cho cơ sở dữ liệu biết "đúng" nghĩa là gì.
- Một lệnh lỗi không tự hủy cả giao dịch trong SQLite; code phải `ROLLBACK`.
- `UPDATE` không khớp hàng nào vẫn "thành công", nên cần kiểm tra số hàng đã sửa.

Bài tiếp theo: `020-migrations`, dùng giao dịch để đổi cấu trúc bảng một cách an toàn.
