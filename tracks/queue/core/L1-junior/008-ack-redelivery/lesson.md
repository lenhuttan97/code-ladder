---
title: "Ack và giao lại"
track: queue/core
level: L1
prereqs:
  - tracks/queue/core/L1-junior/007-delivery-guarantees
status: verified
scene3d: null
sources:
  - https://www.rabbitmq.com/docs/confirms  # ack thủ công, tự động, giao lại, requeue
  - https://www.rabbitmq.com/docs/consumers#acknowledgement-timeout
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Giải thích ack là gì và vì sao gửi **sau** khi xử lý xong.
- Theo dõi một tin nhắn qua các trạng thái sẵn sàng, đang xử lý, đã xong.
- Mô tả chuyện gì xảy ra khi consumer chết giữa chừng.
- Chọn thời gian chờ ack hợp lý.

# Giải thích

Bài 007 nói về bên gửi. Giờ nhìn phía bên kia: broker đã giao tin cho consumer, consumer đang làm thì mất điện. Broker làm sao biết?

## 1. Ack

**Ack** (acknowledgement) là lời báo "tin này tôi làm xong rồi, xóa đi". Trước khi có ack, broker vẫn giữ tin. Tin nhắn đi qua ba trạng thái:

```
sẵn sàng --giao--> đang xử lý --ack--> xóa
    ^                  |
    +--hết hạn / consumer chết--+
```

Tin "đang xử lý" không giao cho ai khác. Consumer mất kết nối, hoặc quá hạn mà chưa ack, thì tin về lại "sẵn sàng" và được **giao lại**.

## 2. Ack lúc nào

| | Consumer chết giữa chừng | Mức bảo đảm |
|---|---|---|
| Ack **trước** khi xử lý | tin đã bị xóa, việc chưa làm: **mất** | at-most-once |
| Ack **sau** khi xử lý | tin được giao lại, làm lần nữa: có thể **trùng** | at-least-once |

Hầu hết công việc cần ack sau. "Tự động ack" (`autoAck`) trong nhiều thư viện nghĩa là ack trước; tiện nhưng dễ mất tin.

## 3. Từ chối

Consumer cũng có thể nói "tôi không làm được" (**nack** hoặc **reject**), kèm lựa chọn trả lại hàng đợi hay bỏ. Trả lại **ngay** một tin luôn lỗi thì nó quay vòng mãi; bài 010 và 011 xử lý chuyện này.

## 4. Thời gian chờ

Quá ngắn: việc còn đang làm mà tin đã được giao cho người khác, hai nơi cùng làm. Quá dài: consumer chết mà tin nằm chờ rất lâu. Chọn dài hơn hẳn thời gian xử lý lâu nhất bình thường. RabbitMQ giao lại ngay khi kết nối đứt, và có thêm một hạn chờ ack; Amazon SQS thì chỉ dựa vào hạn chờ.

# Ví dụ

`code/broker.py` là một broker nhỏ nằm trong bộ nhớ, dùng **đồng hồ giả**: `broker.wait(30)` nhảy tới 30 giây mà không phải chờ thật. Các phương thức: `send`, `receive`, `ack`, `reject`, `wait`. Bạn không cần đọc hết code của nó.

## Ví dụ mẫu (I Do): `crash.py`

Hai kiểu consumer xử lý ba tin. Consumer chết đúng lúc đang làm tin `B` lần đầu.

```python
from broker import Broker


def run(ack_first):
    broker = Broker(ack_timeout=30)
    for body in ["A", "B", "C"]:
        broker.send(body)

    done = []
    crashed = False
    while len(broker) > 0:
        message = broker.receive()
        if message is None:
            broker.wait(10)
            continue
        if ack_first:
            broker.ack(message)
        if message.body == "B" and not crashed:
            crashed = True
            continue  # the consumer dies here and a new one starts
        done.append(f"{message.body} (lần giao {message.deliveries})")
        if not ack_first:
            broker.ack(message)
    return done


print("Ack trước:", run(ack_first=True))
print("Ack sau:  ", run(ack_first=False))
```

Kết quả:

```text
Ack trước: ['A (lần giao 1)', 'C (lần giao 1)']
Ack sau:   ['A (lần giao 1)', 'C (lần giao 1)', 'B (lần giao 2)']
```

Vì sao như vậy?

- Ack trước: broker đã xóa `B` khi consumer chết. Không ai biết là thiếu, không có lỗi nào được báo.
- Ack sau: `B` nằm ở trạng thái đang xử lý, hết 30 giây thì được giao lại.
- `C` xong **trước** `B`. Giao lại làm đổi thứ tự; nếu thứ tự quan trọng thì phải thiết kế riêng (L2).
- `deliveries` cho biết đây là lần giao thứ mấy. Broker thật cũng có thông tin tương tự.

## Cùng làm (We Do): `we_do_slow.py`

Yêu cầu: chết **sau** khi làm xong nhưng **trước** khi ack. Đếm số email khách nhận.

Điền các chỗ trống. Gợi ý: việc nào đã xảy ra rồi, broker biết điều đó chưa?

```python
broker = Broker(ack_timeout=30)
broker.send("chào mừng")
emails = []

message = broker.receive()
emails.append(message.body)
# the consumer dies here, before ____
broker.wait(____)

message = broker.receive()
emails.append(message.body)
broker.____(message)
```

Đáp án (`we_do_slow.py`):

```python
from broker import Broker

broker = Broker(ack_timeout=30)
broker.send("chào mừng")
emails = []

message = broker.receive()
emails.append(message.body)
# the consumer dies here, before ack
print("Sau 20 giây:", "chưa giao lại" if broker.wait(20) or broker.receive() is None else "đã giao lại")
broker.wait(10)

message = broker.receive()
emails.append(message.body)
broker.ack(message)
print("Khách nhận", len(emails), "email, còn", len(broker), "tin trong hàng")
```

Kết quả:

```text
Sau 20 giây: chưa giao lại
Khách nhận 2 email, còn 0 tin trong hàng
```

Ack sau không làm mất tin, nhưng để lọt trường hợp này. Không có cách đặt ack nào tránh được cả hai; bài 009 giải quyết phần trùng.

## Tự làm (You Do)

1. **`you_do_1_short_timeout.py`** — hạn chờ 5 giây nhưng việc mất 8 giây. Consumer 1 nhận tin; sau 8 giây, trước khi nó ack, consumer 2 hỏi tin. In số lần giao của tin mà consumer 2 nhận được. Kết quả: `2`.
2. **`you_do_2_reject.py`** — gửi `"hỏng"` và `"tốt"`. Consumer từ chối `"hỏng"` và trả lại ngay, xử lý `"tốt"` bình thường. Chạy 6 lượt nhận, đếm số lần `"hỏng"` được giao. Kết quả: `5`.
3. Hàng đợi có 1000 tin, một consumer nhận hết về bộ nhớ rồi mới làm từng cái. Nó chết sau 10 tin. Bao nhiêu tin phải giao lại? Giới hạn số tin nhận trước (**prefetch**) giúp gì?

# Lỗi hay gặp

## 1. Ack ngay khi nhận

Chạy êm lúc thử, mất tin khi máy chủ khởi động lại. Vì sao: ack nghĩa là "xong", mà việc chưa làm. Cách sửa: đặt ack ở dòng cuối, sau khi kết quả đã được lưu.

## 2. Quên ack

Đoạn này làm đi làm lại một việc (`wrong_no_ack.py`):

```python
from broker import Broker

broker = Broker(ack_timeout=30)
broker.send("gửi hóa đơn")
sent = 0
for _ in range(3):
    if broker.receive() is not None:
        sent += 1
    broker.wait(30)
print("Đã gửi", sent, "hóa đơn, còn", len(broker), "tin")
```

Kết quả:

```text
Đã gửi 3 hóa đơn, còn 1 tin
```

Vì sao: broker không biết việc đã xong. Cách sửa: `broker.ack(message)` sau khi làm xong, và để ý mọi nhánh `return` sớm trong consumer.

## 3. Bắt mọi lỗi rồi vẫn ack

`try: ... except Exception: pass` rồi ack: tin lỗi biến mất không dấu vết. Cách sửa: chỉ ack khi thành công; lỗi thì thử lại có giới hạn (bài 010) hoặc đưa vào dead letter (bài 011).

# Tóm tắt

- Ack là "xong, xóa đi"; chưa ack thì broker còn giữ tin.
- Ack trước có thể mất, ack sau có thể trùng. Chọn ack sau.
- Consumer chết hoặc quá hạn thì tin được giao lại, thứ tự có thể đổi.
- Hạn chờ dài hơn hẳn thời gian xử lý bình thường.

Bài tiếp theo: `009-idempotency` — xử lý trùng mà kết quả vẫn đúng.
