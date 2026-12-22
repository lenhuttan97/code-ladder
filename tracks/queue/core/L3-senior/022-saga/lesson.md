---
title: "Saga: một nghiệp vụ, nhiều service, không có giao dịch chung"
track: queue/core
level: L3
prereqs:
  - tracks/queue/core/L3-senior/021-event-driven-architecture
  - tracks/queue/core/L2-mid/015-outbox-pattern
  - tracks/queue/core/L1-junior/009-idempotency
status: verified
scene3d: null
sources:
  - https://microservices.io/patterns/data/saga.html
  - https://learn.microsoft.com/en-us/azure/architecture/patterns/saga
  - https://learn.microsoft.com/en-us/azure/architecture/patterns/compensating-transaction
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao không dùng được một giao dịch cho nhiều service.
2. Viết saga kiểu orchestration, có bước bù cho từng bước đã làm.
3. So sánh orchestration với choreography và chọn theo độ phức tạp.
4. Bảo đảm saga tiếp tục đúng sau khi tiến trình chết giữa chừng.

# Giải thích

Đặt hàng gồm: giữ hàng, trừ tiền, đặt xe giao. Trong một database, bài `database/core#019` gói chúng vào `BEGIN ... COMMIT`. Khi mỗi việc thuộc một service với database riêng, không có `ROLLBACK` chung nào cả.

## Saga

**Saga** là chuỗi giao dịch nhỏ, mỗi cái nằm trọn trong một service. Bước thứ ba thất bại thì chạy **bước bù** (compensating transaction) cho bước hai và bước một.

Bước bù không phải là quay ngược thời gian. Hoàn tiền là một giao dịch **mới**, khách vẫn thấy cả hai dòng trên sao kê. Có việc không bù được, như email đã gửi; hãy xếp những việc đó **cuối cùng**.

## Hai cách điều phối

| | Orchestration | Choreography |
|---|---|---|
| Ai biết trình tự | Một bộ điều phối | Không ai; mỗi service phản ứng với sự kiện |
| Đọc hiểu luồng | Dễ, ở một chỗ | Khó, rải ở nhiều service |
| Thêm bước | Sửa bộ điều phối | Thêm người nghe |
| Hợp với | Từ 4 bước, có rẽ nhánh | 2 tới 3 bước đơn giản |

## Saga thiếu chữ I

Giữa chừng, người khác **thấy được** trạng thái dở: hàng đã giữ mà đơn chưa xác nhận. Vì vậy đặt tên trạng thái rõ ràng, như `PENDING`, và chỉ coi đơn là thật khi saga xong.

# Ví dụ

`services.py` có ba service. Mỗi hành động nhận `order_id` và làm lại lần hai cũng không sao:

```python
"""Three services. Each one owns its data; there is no shared transaction."""


class Refused(Exception):
    """A business refusal: trying again will not help."""


class Stock:
    def __init__(self, quantity):
        self.quantity = quantity
        self.reserved = {}

    def reserve(self, order_id, quantity):
        if order_id in self.reserved:
            return
        if quantity > self.quantity:
            raise Refused("not enough stock")
        self.quantity -= quantity
        self.reserved[order_id] = quantity

    def release(self, order_id):
        self.quantity += self.reserved.pop(order_id, 0)


class Payment:
    def __init__(self, balance):
        self.balance = balance
        self.charged = {}

    def charge(self, order_id, amount):
        if order_id in self.charged:
            return
        if amount > self.balance:
            raise Refused("card declined")
        self.balance -= amount
        self.charged[order_id] = amount

    def refund(self, order_id):
        self.balance += self.charged.pop(order_id, 0)


class Delivery:
    def __init__(self, open_days=("mon",)):
        self.open_days = open_days
        self.booked = {}

    def book(self, order_id, day):
        if day not in self.open_days:
            raise Refused("no truck on " + day)
        self.booked[order_id] = day

    def cancel(self, order_id):
        self.booked.pop(order_id, None)
```

## Ví dụ mẫu (I Do)

### Không có bước bù

```python
from services import Delivery, Payment, Refused, Stock

stock, payment, delivery = Stock(10), Payment(100), Delivery()
try:
    stock.reserve(1, 3)
    payment.charge(1, 40)
    delivery.book(1, "sun")
except Refused as reason:
    print("order failed:", reason)
print("stock:", stock.quantity, "| balance:", payment.balance, "| deliveries:", len(delivery.booked))
```

```
order failed: no truck on sun
stock: 7 | balance: 60 | deliveries: 0
```

Khách mất 40, kho mất 3, mà không có đơn hàng nào.

### Orchestration

`orchestrator.py`:

```python
"""Orchestration: one coordinator knows the steps and how to undo each of them."""
from services import Delivery, Payment, Refused, Stock


def place_order(order_id, quantity, amount, day, stock, payment, delivery):
    steps = [
        ("stock", lambda: stock.reserve(order_id, quantity), lambda: stock.release(order_id)),
        ("payment", lambda: payment.charge(order_id, amount), lambda: payment.refund(order_id)),
        ("delivery", lambda: delivery.book(order_id, day), lambda: delivery.cancel(order_id)),
    ]
    log, undo = [], []
    for name, action, compensate in steps:
        try:
            action()
        except Refused as reason:
            log.append(f"{name} refused: {reason}")
            for done, compensate_done in reversed(undo):
                compensate_done()
                log.append(f"undo {done}")
            return False, log
        log.append(f"{name} ok")
        undo.append((name, compensate))
    return True, log


if __name__ == "__main__":
    stock, payment, delivery = Stock(10), Payment(100), Delivery()
    for order_id, day in ((1, "mon"), (2, "sun")):
        ok, log = place_order(order_id, 3, 40, day, stock, payment, delivery)
        print("order", order_id, "confirmed" if ok else "cancelled", log)
    print("stock:", stock.quantity, "| balance:", payment.balance)
```

```
order 1 confirmed ['stock ok', 'payment ok', 'delivery ok']
order 2 cancelled ['stock ok', 'payment ok', 'delivery refused: no truck on sun', 'undo payment', 'undo stock']
stock: 7 | balance: 60
```

- Mỗi bước khai báo hành động và cách bù **cạnh nhau**, nên khó quên.
- Bù theo thứ tự **ngược**: hoàn tiền trước, trả hàng sau.
- Chỉ bù những bước đã làm.
- Sau đơn 2 thất bại, kho và số dư đúng bằng lúc sau đơn 1.

`Refused` là từ chối về nghiệp vụ. Lỗi mạng tạm thời thì khác: phải **thử lại** (bài 010), chưa vội bù.

### Choreography

`choreography.py`:

```python
"""Choreography: nobody is in charge, every service reacts to events."""
from collections import defaultdict, deque

from services import Payment, Refused, Stock


def run(first_event, handlers):
    queue, history = deque([first_event]), []
    while queue:
        name, order = queue.popleft()
        history.append(name)
        for handler in handlers[name]:
            queue.extend((event, order) for event in handler(order))
    return history


def build(stock, payment):
    handlers = defaultdict(list)

    def reserve(order):
        try:
            stock.reserve(order["id"], order["quantity"])
            return ["StockReserved"]
        except Refused:
            return ["StockRefused"]

    def charge(order):
        try:
            payment.charge(order["id"], order["amount"])
            return ["PaymentTaken"]
        except Refused:
            return ["PaymentRefused"]

    def release(order):
        stock.release(order["id"])
        return ["StockReleased"]

    handlers["OrderPlaced"].append(reserve)
    handlers["StockReserved"].append(charge)
    handlers["PaymentTaken"].append(lambda order: ["OrderConfirmed"])
    handlers["PaymentRefused"].append(release)
    handlers["StockReleased"].append(lambda order: ["OrderCancelled"])
    handlers["StockRefused"].append(lambda order: ["OrderCancelled"])
    return handlers


if __name__ == "__main__":
    stock = Stock(10)
    handlers = build(stock, Payment(50))
    for order_id in (1, 2):
        print(run(("OrderPlaced", {"id": order_id, "quantity": 3, "amount": 40}), handlers))
    print("stock:", stock.quantity)
```

```
['OrderPlaced', 'StockReserved', 'PaymentTaken', 'OrderConfirmed']
['OrderPlaced', 'StockReserved', 'PaymentRefused', 'StockReleased', 'OrderCancelled']
stock: 7
```

Không chỗ nào liệt kê ba bước theo thứ tự. Phải đọc hết các `handlers` mới dựng lại được luồng. Với hai service thì gọn; với sáu service thì cần sơ đồ, và dễ tạo ra vòng sự kiện.

## Cùng làm (We Do): thêm bước

Thêm bước "tích điểm" sau khi trả tiền, trước khi đặt xe. Điền chỗ trống trong danh sách `steps`:

```python
("payment", lambda: payment.charge(order_id, amount), lambda: payment.refund(order_id)),
("points", lambda: points.add(order_id, amount // 10), lambda: points.____(order_id)),
("delivery", ...),
```

Rồi trả lời: gửi email xác nhận nên đứng ở đâu?

Gợi ý: đặt xe bị từ chối thì khách có được giữ điểm không? Email thì thu hồi được không?

Đáp án: một phương thức trừ lại đúng số điểm đã cộng cho đơn đó, như `points.remove`. Email đứng cuối cùng, sau khi mọi bước có thể thất bại đã xong.

## Tự làm (You Do)

1. Viết test: dù bước nào từ chối, ba service cũng trở lại như ban đầu.
2. Bước bù `refund` gặp lỗi mạng. Bộ điều phối nên làm gì?
3. Tiến trình điều phối chết ngay sau khi trừ tiền. Viết `run_saga(steps, saved)` để khởi động lại thì chạy tiếp, không trừ tiền lần nữa.

Lời giải bài 1 nằm trong `test_saga.py`.

Lời giải bài 2: thử lại tới khi được. Bước bù không được phép "từ chối". Quá nhiều lần thì đưa vào dead letter và báo người xử lý.

Lời giải bài 3 (`durable.py`):

```python
"""Exercise 3: remember every finished step, so that a restart continues the saga."""


class Crash(Exception):
    pass


def run_saga(steps, saved, crash_after=None):
    """steps: [(name, action)]. saved: a list that survives a crash (a table in real life)."""
    for name, action in steps:
        if name in saved:
            continue
        action()
        if name == crash_after:
            raise Crash(name)
        saved.append(name)
```

`durable_demo.py` cho nó chết sau khi trừ tiền nhưng **trước khi** kịp lưu:

```
crashed, saved steps: ['stock'] | balance: 60
after restart: ['stock', 'payment', 'delivery'] | balance: 60
```

`payment` không có trong `saved` nên được gọi lại. Số dư vẫn là 60, nhờ `charge` nhận ra `order_id` đã trừ. Lưu tiến độ và idempotency phải đi cùng nhau.

# Lỗi hay gặp

## 1. Bước bù không idempotent

Tin nhắn "hoàn tiền" được giao hai lần thì khách nhận tiền hai lần.

Sửa: bù theo `order_id`, và lần thứ hai không làm gì, như `release` ở trên.

## 2. Đặt việc không bù được ở đầu

Gửi email "Đơn đã xác nhận" ở bước một, rồi thẻ bị từ chối.

Sửa: xếp theo thứ tự: việc hay thất bại và dễ bù trước, việc không bù được sau cùng.

## 3. Dùng saga khi một database là đủ

Tách đơn hàng và chi tiết đơn thành hai service rồi viết saga để giữ chúng khớp nhau là tự tạo việc.

Sửa: dữ liệu luôn thay đổi cùng nhau thì để cùng một service, dùng giao dịch thường.

# Tóm tắt

- Mỗi service một giao dịch; saga nối chúng lại.
- Thất bại thì bù ngược các bước đã làm; bù là giao dịch mới.
- Orchestration dễ đọc khi nhiều bước; choreography gọn khi ít bước.
- Lưu tiến độ, và mọi bước cùng bước bù phải idempotent.
- Trạng thái dở dang có thể bị nhìn thấy, nên phải có tên cho nó.

Bài tiếp theo: `023-exactly-once-reality`, lời hứa "đúng một lần" thật ra có nghĩa gì.
