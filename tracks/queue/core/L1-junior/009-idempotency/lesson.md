---
title: "Idempotency: xử lý trùng mà kết quả vẫn đúng"
track: queue/core
level: L1
prereqs:
  - tracks/queue/core/L1-junior/008-ack-redelivery
status: verified
scene3d: null
sources:
  - https://microservices.io/patterns/communication-style/idempotent-consumer.html  # lưu id đã xử lý cùng transaction
  - https://sqlite.org/lang_conflict.html  # INSERT OR IGNORE
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nhận ra thao tác nào làm hai lần vẫn như một lần.
- Lưu id đã xử lý và bỏ qua bản trùng.
- Giải thích vì sao phải ghi id và kết quả trong **cùng một transaction**.
- Chọn khóa idempotency đúng.

# Giải thích

Bài 008 kết luận: ack sau thì không mất tin, nhưng có thể làm một việc hai lần. Thay vì cố ngăn trùng, ta viết consumer sao cho trùng **không gây hại**.

## 1. Idempotent

Một thao tác **idempotent** khi làm nhiều lần cho kết quả như làm một lần. Bấm nút gọi thang máy năm lần, thang vẫn tới một lần.

| Idempotent sẵn | Không idempotent |
|---|---|
| đặt trạng thái đơn là `paid` | cộng 50 vào số dư |
| xóa file `a.txt` | gửi một email |
| ghi đè giá thành 5000 | thêm một dòng vào bảng |

Mẹo rẻ nhất là đổi cách viết tin nhắn: "số dư mới là 150" thay cho "cộng 50". Chỉ dùng được khi thứ tự được bảo đảm.

## 2. Nhớ những gì đã làm

Khi thao tác không idempotent sẵn, ghi lại id của mỗi tin đã xử lý. Tin tới mà id đã có thì ack luôn, không làm gì.

## 3. Hai việc, một transaction

Consumer làm hai việc: ghi kết quả, ghi id. Chết ở giữa thì:

- ghi id trước: id đã có mà kết quả chưa, lần sau bỏ qua → **mất**;
- ghi kết quả trước: lần sau không thấy id, làm lại → **trùng**.

Cách đúng là để cả hai trong **một transaction** của cơ sở dữ liệu: cùng được, hoặc cùng không (`database/core#019`).

## 4. Khóa nào

Khóa phải **giống nhau** ở mọi lần gửi lại và **khác nhau** giữa hai yêu cầu thật. Id do bên gửi tạo trước lần gửi đầu là tốt nhất. Không dùng thời điểm nhận, cũng không dùng riêng số tiền.

Việc ra ngoài cơ sở dữ liệu (gửi email, gọi API) không nằm trong transaction được. Hãy gửi kèm khóa cho bên đó nếu họ hỗ trợ; nhiều API thanh toán nhận **idempotency key**.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả. Kết quả lưu trong SQLite bằng module `sqlite3` của Python.

## Ví dụ mẫu (I Do): `wallet.py`

Nạp tiền vào ví. Broker giao tin `nap-1` hai lần.

```python
import sqlite3


def open_database():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE wallets (owner TEXT PRIMARY KEY, balance INTEGER NOT NULL)")
    db.execute("CREATE TABLE processed (message_id TEXT PRIMARY KEY)")
    db.execute("INSERT INTO wallets VALUES ('Lan', 0)")
    return db


def balance(db):
    return db.execute("SELECT balance FROM wallets WHERE owner = 'Lan'").fetchone()[0]


def handle(db, message_id, amount, crash=False):
    """Apply the message once. Return False when it was already applied."""
    db.execute("BEGIN")
    try:
        added = db.execute("INSERT OR IGNORE INTO processed VALUES (?)", (message_id,)).rowcount
        if added == 0:
            db.execute("ROLLBACK")
            return False
        if crash:
            raise RuntimeError("mất điện")
        db.execute("UPDATE wallets SET balance = balance + ? WHERE owner = 'Lan'", (amount,))
        db.execute("COMMIT")
        return True
    except BaseException:
        db.execute("ROLLBACK")
        raise


if __name__ == "__main__":
    db = open_database()
    for message_id, amount in [("nap-1", 50), ("nap-1", 50), ("nap-2", 50)]:
        print(message_id, "đã cộng" if handle(db, message_id, amount) else "bỏ qua, đã làm rồi")
    print("Số dư:", balance(db))

    try:
        handle(db, "nap-3", 100, crash=True)
    except RuntimeError:
        print("Chết giữa chừng, số dư:", balance(db))
    print("Giao lại:", handle(db, "nap-3", 100), "- số dư:", balance(db))
```

Kết quả:

```text
nap-1 đã cộng
nap-1 bỏ qua, đã làm rồi
nap-2 đã cộng
Số dư: 100
Chết giữa chừng, số dư: 100
Giao lại: True - số dư: 200
```

Vì sao viết thế này?

- `message_id` là khóa chính nên cơ sở dữ liệu tự chặn trùng. `INSERT OR IGNORE` không báo lỗi khi trùng, chỉ thêm 0 dòng; `rowcount` cho biết điều đó. Cách này đúng cả khi hai consumer chạy cùng lúc, còn "`SELECT` xem có chưa rồi `INSERT`" thì không.
- `nap-3` chết **sau** khi ghi id nhưng `ROLLBACK` xóa luôn id đó. Lần giao lại vẫn được làm.
- `nap-1` và `nap-2` cùng 50 nhưng khác id nên đều được cộng.
- Chỗ gọi ack trong cả hai trường hợp `True` và `False`: đã làm rồi cũng là xong.

## Cùng làm (We Do): `we_do_set_status.py`

Yêu cầu: có hai tin về đơn hàng, `"paid"` rồi `"shipped"`, và tin `"paid"` bị giao lại **sau** `"shipped"`. Mỗi tin có `version` tăng dần. Chỉ áp dụng tin mới hơn trạng thái đang có.

Điền các chỗ trống. Gợi ý: đặt trạng thái là idempotent, nhưng tin cũ tới muộn thì sao?

```python
def apply(order, message):
    if ____:
        return False
    order["status"] = message["status"]
    order["version"] = ____
    return True
```

Đáp án (`we_do_set_status.py`):

```python
def apply(order, message):
    if message["version"] <= order["version"]:
        return False
    order["status"] = message["status"]
    order["version"] = message["version"]
    return True


order = {"status": "new", "version": 0}
paid = {"status": "paid", "version": 1}
shipped = {"status": "shipped", "version": 2}
for message in [paid, shipped, paid]:
    print(message["status"], apply(order, message), "->", order["status"])
```

Kết quả:

```text
paid True -> paid
shipped True -> shipped
paid False -> shipped
```

Không có `version`, bản `paid` tới muộn sẽ kéo đơn đã giao về lại `paid`. Một so sánh này lo cả trùng lẫn sai thứ tự, và không cần bảng id.

## Tự làm (You Do)

1. **`you_do_1_classify.py`** — chạy mỗi thao tác hai lần trên dữ liệu nhỏ và in thao tác nào idempotent: đặt giá thành 5000, tăng giá thêm 1000, thêm phần tử vào `set`, thêm phần tử vào `list`. Kết quả: `True False True False`.
2. **`you_do_2_key.py`** — tin nhắn không có id. Viết `make_key(message)` từ `order_id` và `action`. Kiểm tra: cùng đơn cùng hành động thì trùng khóa; khác hành động thì khác. Kết quả: `True False`.
3. Bảng `processed` lớn dần mãi. Khi nào xóa được dòng cũ? Rủi ro khi xóa quá sớm?

# Lỗi hay gặp

## 1. Ghi id và kết quả ở hai transaction

Đoạn này làm mất tiền khi chết ở giữa (`wrong_two_steps.py`):

```python
processed = set()
balance = 0


def handle(message_id, amount, crash=False):
    global balance
    if message_id in processed:
        return
    processed.add(message_id)
    if crash:
        return
    balance += amount


handle("nap-1", 50, crash=True)
handle("nap-1", 50)
print("Số dư:", balance)
```

Kết quả:

```text
Số dư: 0
```

Vì sao: id đã được nhớ nhưng tiền chưa cộng, nên lần giao lại bị bỏ qua. Cách sửa: một transaction cho cả hai.

## 2. Lấy khóa thay đổi theo lần gửi

Dùng thời gian hiện tại hoặc số ngẫu nhiên tạo **lúc gửi lại** thì mỗi bản một khóa, không bỏ trùng được. Cách sửa: tạo khóa một lần, lưu cùng yêu cầu.

## 3. Nhớ id trong bộ nhớ của consumer

Khởi động lại là quên hết; chạy hai consumer thì mỗi cái nhớ một phần. Cách sửa: lưu ở nơi dùng chung và bền, tốt nhất là cùng cơ sở dữ liệu với kết quả.

# Tóm tắt

- Idempotent: làm nhiều lần như làm một lần.
- Đặt giá trị thì an toàn sẵn; cộng dồn, gửi, thêm dòng thì phải nhớ id.
- Ghi id và kết quả trong cùng transaction, để khóa chính chặn trùng.
- Khóa cố định qua mọi lần gửi lại; bản trùng vẫn phải ack.

Bài tiếp theo: `010-retry-backoff` — thử lại khi lỗi mà không làm mọi thứ tệ hơn.
