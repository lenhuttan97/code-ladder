---
title: "Kiến trúc hướng sự kiện: ba cách dùng sự kiện"
track: queue/core
level: L3
prereqs:
  - tracks/queue/core/L2-mid/020-project-order-pipeline
status: verified
scene3d: null
sources:
  - https://martinfowler.com/articles/201701-event-driven.html
  - https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing
  - https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt event notification, event-carried state transfer và event sourcing.
2. Chọn cách phù hợp dựa trên ai cần dữ liệu và dữ liệu được phép cũ bao lâu.
3. Dựng lại trạng thái từ chuỗi sự kiện, ở hiện tại và ở một thời điểm cũ.
4. Nêu cái giá của mỗi cách.

# Giải thích

Bài 020 cho service đơn hàng gửi tin nhắn cho service khác. Khi hệ thống có hai mươi service, "gửi sự kiện" vẫn còn mơ hồ: gửi **cái gì** trong đó?

**Sự kiện** là một việc **đã xảy ra**, đặt tên ở thì quá khứ: `OrderPlaced`, `AddressChanged`. Khác với **lệnh** như `SendEmail`, vốn yêu cầu ai đó làm gì. Người gửi sự kiện không cần biết ai nghe.

## Cách 1: chỉ báo tin (event notification)

Sự kiện chỉ có `id`. Ai cần chi tiết thì gọi lại hỏi.

## Cách 2: mang theo dữ liệu (event-carried state transfer)

Sự kiện có đủ dữ liệu. Người nghe giữ một bản sao và không phải gọi lại.

## Cách 3: sự kiện là dữ liệu gốc (event sourcing)

Không lưu "số dư là 75". Lưu chuỗi "nạp 100, rút 30, nạp 5" và tính ra số dư. Trạng thái hiện tại chỉ là kết quả tính từ sự kiện.

| | Báo tin | Mang dữ liệu | Event sourcing |
|---|---|---|---|
| Người nghe phụ thuộc người gửi lúc xử lý | Có, phải gọi lại | Không | Không |
| Dữ liệu ở người nghe | Luôn lấy bản mới | Bản sao, có thể cũ | Tính từ chuỗi |
| Biết lịch sử | Không | Không | Có, đầy đủ |
| Độ khó | Thấp | Vừa | Cao |

# Ví dụ

`bus.py` là một bus trong bộ nhớ. Trong hệ thật, chỗ này là RabbitMQ hoặc Kafka:

```python
"""An in-memory bus: every subscriber gets every event of a type, in order."""
from collections import defaultdict


class Bus:
    def __init__(self):
        self._handlers = defaultdict(list)

    def subscribe(self, event_type, handler):
        self._handlers[event_type].append(handler)

    def publish(self, event_type, data):
        for handler in self._handlers[event_type]:
            handler(data)
```

## Ví dụ mẫu (I Do)

### Báo tin và mang dữ liệu

`three_styles.py`: khách đổi địa chỉ, service giao hàng cần biết:

```python
from bus import Bus

CUSTOMERS = {7: {"name": "Lan", "address": "12 Tran Phu"}}
calls = 0


def fetch_customer(customer_id):
    """Stands for a network call to the customer service."""
    global calls
    calls += 1
    return CUSTOMERS[customer_id]


bus = Bus()
bus.subscribe("AddressChanged", lambda event: print("notification ->", fetch_customer(event["id"])["address"]))
bus.publish("AddressChanged", {"id": 7})
print("calls back to the customer service:", calls)

calls = 0
addresses = {}
bus.subscribe("AddressChangedFull", lambda event: addresses.update({event["id"]: event["address"]}))
bus.publish("AddressChangedFull", {"id": 7, "address": "12 Tran Phu"})
print("carried state ->", addresses[7], "| calls:", calls)
```

```
notification -> 12 Tran Phu
calls back to the customer service: 1
carried state -> 12 Tran Phu | calls: 0
```

Cách đầu gọi ngược lại service khách hàng. Có 5 người nghe thì mỗi lần đổi địa chỉ tạo 5 lời gọi, và service khách hàng chết thì không ai xử lý được. Cách sau không gọi lần nào; đổi lại, mỗi người nghe phải tự giữ bản sao.

### Event sourcing

`account.py`:

```python
"""Event sourcing: the events are the data, the balance is computed from them."""


def apply(balance, event):
    match event:
        case {"type": "Deposited", "amount": amount}:
            return balance + amount
        case {"type": "Withdrawn", "amount": amount}:
            return balance - amount
        case _:
            return balance


def balance_of(events, start=0):
    for event in events:
        start = apply(start, event)
    return start


def withdraw(events, amount):
    """Decide with the current state, then return the new event."""
    if amount <= 0:
        raise ValueError("amount must be positive")
    if balance_of(events) < amount:
        raise ValueError("not enough money")
    return {"type": "Withdrawn", "amount": amount}


if __name__ == "__main__":
    events = [{"type": "Deposited", "amount": 100}]
    events.append(withdraw(events, 30))
    events.append({"type": "Deposited", "amount": 5})
    print("now:", balance_of(events))
    print("after the second event:", balance_of(events[:2]))
    print("total withdrawn, a question nobody planned for:",
          sum(e["amount"] for e in events if e["type"] == "Withdrawn"))
```

```
now: 75
after the second event: 70
total withdrawn, a question nobody planned for: 30
```

- `withdraw` kiểm tra luật **trước**, rồi mới tạo sự kiện. Sự kiện đã ghi là việc đã xảy ra, không từ chối được nữa.
- `apply` không bao giờ báo lỗi và bỏ qua loại nó không biết.
- Dòng cuối trả lời một câu hỏi không ai nghĩ tới lúc thiết kế. Bảng chỉ có cột `balance` thì không trả lời được.

Cái giá: chuỗi dài thì tính lâu, phải có ảnh chụp trung gian; sự kiện cũ phải đọc được mãi (bài 024); và truy vấn như "ai có số dư trên 1000" cần một bảng riêng dựng từ sự kiện.

## Cùng làm (We Do): ảnh chụp trung gian

Tài khoản có 50 000 sự kiện. Lưu lại "đã tính 49 000 sự kiện, số dư 820" để khỏi tính từ đầu. Điền chỗ trống:

```python
def balance_with_snapshot(snapshot, events):
    counted, balance = snapshot
    return balance_of(events[____:], ____)
```

Gợi ý: phần nào của chuỗi chưa được tính? Bắt đầu cộng từ số nào?

Đáp án là `counted` và `balance`. Ảnh chụp chỉ là bộ nhớ đệm: xóa đi vẫn tính lại được từ sự kiện.

## Tự làm (You Do)

1. `project_monthly(events)`: từ cùng chuỗi sự kiện, tính tổng tiền nạp theo tháng.
2. Chọn một trong ba cách cho: a) báo cho ứng dụng di động rằng có tin nhắn mới; b) service tìm kiếm cần tên và giá của mọi sản phẩm; c) sổ cái của ngân hàng.
3. Hai người cùng rút tiền từ một chuỗi sự kiện. Viết `append(stream, event, expected_length)` để người đến sau bị từ chối.

Lời giải (`you_do.py`, kiểm tra bằng `test_events.py`):

```python
"""Solutions for the exercises."""
from account import apply, balance_of


def project_monthly(events):
    """Exercise 1: a second view of the same events."""
    totals = {}
    for event in events:
        if event["type"] == "Deposited":
            month = event["on"][:7]
            totals[month] = totals.get(month, 0) + event["amount"]
    return totals


def balance_with_snapshot(snapshot, events):
    """Exercise 2: snapshot = (number of events already counted, balance)."""
    counted, balance = snapshot
    return balance_of(events[counted:], balance)


def append(stream, event, expected_length):
    """Exercise 3: refuse the write when somebody else wrote in between."""
    if len(stream) != expected_length:
        raise RuntimeError(f"stream moved from {expected_length} to {len(stream)}, read again")
    stream.append(event)
```

Lời giải bài 2: a) báo tin; b) mang dữ liệu; c) event sourcing.

# Lỗi hay gặp

## 1. Tin rằng thông báo cho biết trạng thái lúc xảy ra

```python
"""With a bare notification, the reader sees the state of now, not of the event."""
order = {"id": 1, "status": "paid"}
queue = [{"type": "OrderChanged", "id": 1}]
order["status"] = "cancelled"
queue.append({"type": "OrderChanged", "id": 1})

print("notification:", [order["status"] for _ in queue])
print("with state  :", ["paid", "cancelled"])
```

```
notification: ['cancelled', 'cancelled']
with state  : ['paid', 'cancelled']
```

Vì sao: người nghe hỏi lại lúc đơn đã bị hủy, nên thấy "cancelled" hai lần và bỏ sót trạng thái "paid".

Sửa: người nghe cần từng bước thay đổi thì sự kiện phải mang dữ liệu.

## 2. Áp dụng sự kiện đến muộn

```python
"""Events can arrive late. Applying them blindly brings old data back."""
events = [{"id": 7, "version": 2, "address": "new"}, {"id": 7, "version": 1, "address": "old"}]

blind = {}
for event in events:
    blind[event["id"]] = event["address"]

careful = {}
for event in events:
    if event["version"] > careful.get(event["id"], {"version": 0})["version"]:
        careful[event["id"]] = event
print("blind:", blind[7], "| with version check:", careful[7]["address"])
```

```
blind: old | with version check: new
```

Vì sao: hàng đợi có thể giao lại hoặc giao sai thứ tự (bài 013).

Sửa: mỗi sự kiện mang số phiên bản của đối tượng, và bỏ qua bản cũ hơn.

## 3. Dùng sự kiện cho thứ cần câu trả lời ngay

Khách bấm "Thanh toán" và cần biết được hay không. Phát sự kiện rồi chờ một sự kiện khác quay về là tự dựng lại lời gọi hàm, khó hơn và chậm hơn.

Sửa: gọi trực tiếp (HTTP, gRPC). Sự kiện dành cho việc xảy ra sau đó.

## 4. Áp dụng event sourcing cho cả hệ thống

Danh mục sản phẩm sửa vài lần mỗi tháng không cần nó. Bảng thường cộng một bảng lịch sử là đủ.

Sửa: chỉ dùng ở nơi lịch sử chính là nghiệp vụ.

# Tóm tắt

- Sự kiện là việc đã xảy ra; lệnh là yêu cầu.
- Báo tin: nhẹ, nhưng người nghe phải hỏi lại và chỉ thấy hiện tại.
- Mang dữ liệu: người nghe độc lập, nhưng giữ bản sao có thể cũ.
- Event sourcing: chuỗi sự kiện là dữ liệu gốc, trạng thái được tính ra.
- Sự kiện nên có số phiên bản để bỏ qua bản đến muộn.

Bài tiếp theo: `022-saga`, một nghiệp vụ đi qua nhiều service.
