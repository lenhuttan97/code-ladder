---
title: "Exactly-once: lời hứa thật sự là gì?"
track: queue/core
level: L3
prereqs:
  - tracks/queue/core/L1-junior/009-idempotency
  - tracks/queue/core/L3-senior/021-event-driven-architecture
status: verified
scene3d: null
sources:
  - https://kafka.apache.org/documentation/#semantics
  - https://docs.stripe.com/api/idempotent_requests
  - https://www.rabbitmq.com/docs/reliability
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chỉ ra hai chỗ khiến việc **giao** đúng một lần là không thể bảo đảm.
2. Đạt được **kết quả** đúng một lần bằng cách lưu mã tin nhắn cùng giao dịch với kết quả.
3. Giải thích phạm vi của tính năng exactly-once trong Kafka.
4. Xử lý trường hợp gọi ra ngoài, như cổng thanh toán.

# Giải thích

Bài 007 định nghĩa ba mức: nhiều nhất một lần, ít nhất một lần, đúng một lần. Nhiều sản phẩm ghi "exactly-once" trên trang giới thiệu. Bài này xem điều đó đúng tới đâu.

## Chỗ hỏng thứ nhất: người gửi

Người gửi không nhận được trả lời. Tin nhắn bị mất trên đường đi, hay câu trả lời bị mất trên đường về? **Không phân biệt được.** Gửi lại thì có thể thành hai bản; không gửi lại thì có thể mất.

## Chỗ hỏng thứ hai: người nhận

Người nhận làm hai việc: xử lý và xác nhận (ack). Máy có thể chết ở giữa.

- Ack trước: mất tin nhắn.
- Xử lý trước: tin nhắn được giao lại và xử lý hai lần.

Không có thứ tự thứ ba.

## Lối ra

Chấp nhận **giao** ít nhất một lần, và làm cho **tác dụng** chỉ xảy ra một lần. Có người gọi là *effectively once*. Mẹo nằm ở chỗ: ghi "đã xử lý tin nhắn m1" và ghi kết quả trong **cùng một giao dịch**, để không còn khe hở ở giữa.

# Ví dụ

`broker.py` giao ít nhất một lần: chưa ack thì giao lại.

```python
"""At-least-once delivery: a message stays until it is acknowledged."""


class Broker:
    def __init__(self):
        self._messages = []
        self._position = 0

    def send(self, message):
        self._messages.append(message)

    def receive(self):
        """Return the oldest message without an ack, or None."""
        return self._messages[self._position] if self._position < len(self._messages) else None

    def ack(self):
        self._position += 1
```

## Ví dụ mẫu (I Do)

### Hai thứ tự, hai kiểu hỏng

`where_it_breaks.py` cho người nhận chết một lần giữa hai bước:

```python
"""One payment message. The consumer crashes once, between its two steps."""
from broker import Broker


def consume(ack_first):
    broker, paid, crashed = Broker(), [], False
    broker.send({"id": "m1", "amount": 40})
    while message := broker.receive():
        first, second = (broker.ack, lambda: paid.append(message["amount"]))
        if not ack_first:
            first, second = second, first
        first()
        if not crashed:
            crashed = True
            continue
        second()
    return paid


print("ack, then work:", consume(ack_first=True))
print("work, then ack:", consume(ack_first=False))
```

```
ack, then work: []
work, then ack: [40, 40]
```

Ack trước: khách không bị trừ đồng nào. Xử lý trước: bị trừ hai lần.

### Người gửi cũng tạo bản trùng

```python
"""The producer cannot tell 'message lost' from 'answer lost'."""
from broker import Broker


def send_with_retry(broker, message, lost):
    for attempt in range(3):
        if lost != "request" or attempt > 0:
            broker.send(message)
        answer_arrived = attempt > 0
        if answer_arrived:
            return attempt + 1


for lost in ("request", "answer"):
    broker = Broker()
    attempts = send_with_retry(broker, {"id": "m1"}, lost)
    stored = 0
    while broker.receive():
        stored += 1
        broker.ack()
    print(f"{lost} lost: {attempts} attempts, {stored} copies in the queue")
```

```
request lost: 2 attempts, 1 copies in the queue
answer lost: 2 attempts, 2 copies in the queue
```

Từ phía người gửi, hai tình huống trông y hệt nhau: lần đầu không có trả lời, lần hai thì có.

### Kết quả đúng một lần

`consumer.py`:

```python
"""Effectively once: the result and the message id are saved in one transaction."""
import sqlite3


def open_db():
    conn = sqlite3.connect(":memory:", isolation_level=None)
    conn.executescript("""
        CREATE TABLE accounts (id INTEGER PRIMARY KEY, balance INTEGER NOT NULL);
        CREATE TABLE processed_messages (id TEXT PRIMARY KEY);
        INSERT INTO accounts VALUES (1, 0);
    """)
    return conn


def handle(conn, message, crash=False):
    """Return True when the message changed something, False when it was a duplicate."""
    conn.execute("BEGIN IMMEDIATE")
    try:
        seen = conn.execute("INSERT OR IGNORE INTO processed_messages VALUES (?)", (message["id"],))
        if seen.rowcount == 0:
            conn.execute("ROLLBACK")
            return False
        conn.execute("UPDATE accounts SET balance = balance + ? WHERE id = 1", (message["amount"],))
        if crash:
            raise RuntimeError("power cut before COMMIT")
        conn.execute("COMMIT")
        return True
    except BaseException:
        if conn.in_transaction:
            conn.execute("ROLLBACK")
        raise


def balance(conn):
    return conn.execute("SELECT balance FROM accounts WHERE id = 1").fetchone()[0]


if __name__ == "__main__":
    conn = open_db()
    message = {"id": "m1", "amount": 40}
    try:
        handle(conn, message, crash=True)
    except RuntimeError as error:
        print(error, "| balance:", balance(conn))
    print("delivered again:", handle(conn, message), "| balance:", balance(conn))
    print("and again:", handle(conn, message), "| balance:", balance(conn))
```

```
power cut before COMMIT | balance: 0
delivered again: True | balance: 40
and again: False | balance: 40
```

- `INSERT OR IGNORE` cho biết ngay mã này mới hay cũ qua `rowcount`.
- Mất điện trước `COMMIT` thì **cả hai** dòng ghi đều biến mất, nên lần giao lại được xử lý như mới.
- Ack cho broker **sau** `COMMIT`. Chết giữa hai việc đó thì lần giao lại bị nhận ra là trùng.

Bảng `processed_messages` lớn dần. Xóa các mã cũ hơn thời gian broker còn có thể giao lại.

## Kafka hứa điều gì?

Kafka có producer idempotent, tức broker tự bỏ bản gửi trùng, và có giao dịch cho chuỗi "đọc từ topic, xử lý, ghi sang topic khác". Trong phạm vi **từ Kafka tới Kafka**, kết quả là đúng một lần.

Ghi vào database của bạn, gửi email, gọi cổng thanh toán đều nằm **ngoài** phạm vi đó. Tài liệu Kafka cũng nói với hệ thống bên ngoài thì cần hệ thống đó phối hợp. Bạn vẫn phải viết phần như `consumer.py`.

## Cùng làm (We Do): thứ tự các bước

Sắp bốn việc của người nhận cho đúng, rồi điền vào chỗ trống:

`COMMIT` · ghi mã tin nhắn · ack cho broker · ghi kết quả

```
BEGIN → ____ → ____ → ____ → ____
```

Gợi ý: máy chết ở mỗi mũi tên thì chuyện gì xảy ra? Tìm thứ tự mà không mũi tên nào gây mất hay trùng.

Đáp án: ghi mã tin nhắn → ghi kết quả → `COMMIT` → ack. Hai việc đầu đổi chỗ cho nhau được, vì cùng nằm trong giao dịch. Ack phải ở cuối.

## Tự làm (You Do)

1. Viết test ngẫu nhiên: giao trùng và cho chết ở nhiều chỗ, số dư cuối vẫn đúng.
2. Cổng thanh toán của công ty khác không nằm trong giao dịch của bạn. Viết `charge(amount, idempotency_key)` phía cổng, để gọi lại không trừ tiền lần hai.
3. Khóa idempotency nên tạo lúc nào: trước lần gọi đầu, hay mỗi lần gọi một khóa mới?

Lời giải bài 1 nằm trong `test_once.py`. Lời giải bài 2 (`gateway.py`):

```python
"""Exercise 2: the other side must recognise the retry. The key is made once, before the first try."""


class PaymentGateway:
    def __init__(self):
        self._answers = {}
        self.total = 0

    def charge(self, amount, idempotency_key):
        if idempotency_key in self._answers:
            saved_amount, answer = self._answers[idempotency_key]
            if saved_amount != amount:
                raise ValueError("same key, different request")
            return answer
        self.total += amount
        answer = f"receipt-{len(self._answers) + 1}"
        self._answers[idempotency_key] = (amount, answer)
        return answer
```

Cổng thật như Stripe nhận khóa này qua header `Idempotency-Key`. Cùng khóa mà khác số tiền là dấu hiệu lỗi lập trình nên phải báo.

Lời giải bài 3: trước lần gọi đầu, và lưu lại. Mỗi lần một khóa mới thì cổng coi đó là yêu cầu mới.

# Lỗi hay gặp

## 1. Lưu mã tin nhắn ngoài giao dịch

```python
"""Saving the id outside the transaction moves the gap, it does not close it."""
seen, balance = set(), 0


def handle(message, crash):
    global balance
    if message["id"] in seen:
        return
    seen.add(message["id"])
    if crash:
        return
    balance += message["amount"]


handle({"id": "m1", "amount": 40}, crash=True)
handle({"id": "m1", "amount": 40}, crash=False)
print("balance:", balance, "expected 40")
```

```
balance: 0 expected 40
```

Vì sao: đã ghi "xong rồi" trước khi làm. Lần giao lại bị coi là trùng, và tiền không bao giờ được cộng. Lưu mã vào Redis còn kết quả vào PostgreSQL cũng gặp đúng khe hở này.

Sửa: cùng database, cùng giao dịch.

## 2. Gửi email rồi mới lưu

```python
"""A database transaction does not cover an e-mail or a call to another company."""
sent = []


def handle(processed, message, crash):
    if message["id"] in processed:
        return processed
    sent.append(f"mail for {message['id']}")
    if crash:
        return processed
    return processed | {message["id"]}


processed = handle(set(), {"id": "m1"}, crash=True)
processed = handle(processed, {"id": "m1"}, crash=False)
print(sent)
```

```
['mail for m1', 'mail for m1']
```

Vì sao: giao dịch database không thu hồi được email.

Sửa: chấp nhận email có thể trùng, hoặc dùng dịch vụ có khóa idempotency. Với tiền thì bắt buộc phải có khóa.

## 3. Bật exactly-once của Kafka rồi bỏ phần chống trùng

Consumer ghi vào PostgreSQL vẫn có thể ghi hai lần khi nó chết trước lúc lưu offset.

Sửa: vẫn chống trùng ở nơi ghi.

# Tóm tắt

- Không bảo đảm được **giao** đúng một lần, vì mất trả lời và mất tiến trình đều không phân biệt được.
- Bảo đảm được **kết quả** đúng một lần: mã tin nhắn và kết quả cùng một giao dịch, ack sau cùng.
- Kafka lo phần Kafka tới Kafka; phần còn lại là của bạn.
- Gọi ra ngoài thì cần khóa idempotency, tạo trước lần gọi đầu.

Bài tiếp theo: `024-schema-evolution`, đổi cấu trúc tin nhắn khi consumer cũ vẫn chạy.
