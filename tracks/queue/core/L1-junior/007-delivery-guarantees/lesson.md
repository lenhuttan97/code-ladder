---
title: "Bảo đảm giao nhận: tối đa một lần, ít nhất một lần, đúng một lần"
track: queue/core
level: L1
prereqs:
  - tracks/queue/core/L0-beginner/006-queue-vs-pubsub-vs-log
status: verified
scene3d: null
sources:
  - https://kafka.apache.org/documentation/#semantics  # ba mức bảo đảm
  - https://www.rabbitmq.com/docs/reliability  # at-least-once với ack, trùng tin nhắn
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Phát biểu ba mức bảo đảm giao nhận bằng lời của mình.
- Chỉ ra vì sao mất phản hồi khiến bên gửi không biết phải làm gì.
- Chọn mức phù hợp cho một loại tin nhắn.
- Giải thích "đúng một lần" thường được làm bằng cách nào.

# Giải thích

Bài 006 phân biệt queue, pub/sub và log. Loại nào cũng gặp cùng một câu hỏi: tin nhắn có chắc tới nơi không, và có tới **hai lần** không?

## 1. Chỗ khó: mất phản hồi

Bạn gửi tin nhắn và chờ câu "đã nhận". Chờ mãi không thấy. Có hai khả năng:

- Tin nhắn chưa tới nơi.
- Tin nhắn đã tới và đã xử lý, chỉ câu trả lời bị mất.

Từ phía bạn, hai trường hợp **trông y hệt nhau**. Bạn chỉ có hai lựa chọn: gửi lại, hoặc thôi. Hai lựa chọn này sinh ra hai mức bảo đảm đầu tiên.

## 2. Ba mức

| Mức | Làm gì khi không chắc | Hậu quả |
|---|---|---|
| **at-most-once** (tối đa một lần) | không gửi lại | có thể **mất** |
| **at-least-once** (ít nhất một lần) | gửi lại tới khi có xác nhận | có thể **trùng** |
| **exactly-once** (đúng một lần) | kết quả cuối như thể xử lý một lần | khó, có điều kiện |

## 3. "Đúng một lần" thật ra là gì

Không thể bảo đảm tin nhắn chỉ **đi qua dây** một lần. Thứ làm được là **kết quả** chỉ xảy ra một lần: giao ít nhất một lần, cộng với bên nhận biết bỏ qua bản trùng. Bài 009 dạy cách làm.

Sản phẩm quảng cáo "exactly-once" thường chỉ đúng trong phạm vi của nó. Kafka làm được khi đọc từ Kafka rồi ghi lại vào Kafka. Gửi email hay gọi API bên ngoài thì nằm ngoài phạm vi đó.

## 4. Chọn mức nào

- Mất một chút không sao, cần nhanh: số đo nhiệt độ mỗi giây, đếm lượt xem → at-most-once.
- Không được mất: đơn hàng, email xác nhận, thanh toán → at-least-once, và bên nhận phải chịu được trùng.

At-least-once là mặc định hợp lý cho hầu hết công việc.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `unreliable_network.py`

Gửi 6 tin nhắn qua một mạng hay rớt. Mạng rớt theo kịch bản cố định: lần truyền nào nằm trong `lost_requests` thì tin không tới, nằm trong `lost_replies` thì tin tới nhưng xác nhận bị mất.

```python
class Network:
    def __init__(self, lost_requests, lost_replies):
        self.lost_requests = lost_requests
        self.lost_replies = lost_replies
        self.attempt = 0
        self.received = []

    def send(self, message):
        """Return True only when the sender sees the confirmation."""
        self.attempt += 1
        if self.attempt in self.lost_requests:
            return False
        self.received.append(message)
        return self.attempt not in self.lost_replies


def send_at_most_once(network, messages):
    for message in messages:
        network.send(message)


def send_at_least_once(network, messages):
    for message in messages:
        while not network.send(message):
            pass


if __name__ == "__main__":
    for send in (send_at_most_once, send_at_least_once):
        network = Network(lost_requests={2}, lost_replies={5})
        send(network, ["A", "B", "C", "D", "E", "F"])
        print(f"{send.__name__}: {network.received}")
```

Kết quả:

```text
send_at_most_once: ['A', 'C', 'D', 'E', 'F']
send_at_least_once: ['A', 'B', 'C', 'D', 'D', 'E', 'F']
```

Vì sao như vậy?

- Tối đa một lần: lần truyền thứ 2 (B) bị rớt, không ai gửi lại, B mất hẳn.
- Ít nhất một lần: B được gửi lại nên có mặt. Nhưng tới lần truyền thứ 5, D đã tới mà xác nhận bị mất; bên gửi tưởng hỏng nên gửi lại, và D xuất hiện hai lần.
- `send` trả về `False` cho **cả hai** kiểu hỏng. Đó chính là chỗ khó ở mục 1: bên gửi không phân biệt được.
- `while not ...` lặp vô hạn chỉ để minh họa; bài 010 dạy cách giới hạn.

## Cùng làm (We Do): `we_do_dedupe.py`

Yêu cầu: giữ cách gửi ít nhất một lần, nhưng bên nhận bỏ bản trùng để **kết quả** chỉ tính một lần. Mỗi tin nhắn là `(id, số tiền)`.

Điền các chỗ trống. Gợi ý: hai đơn khác nhau có thể cùng số tiền, vậy so bằng gì?

```python
def total_amount(received):
    seen = ____
    total = 0
    for message_id, amount in received:
        if ____:
            continue
        ____
        total += amount
    return total
```

Đáp án (`we_do_dedupe.py`):

```python
from unreliable_network import Network, send_at_least_once


def total_amount(received):
    seen = set()
    total = 0
    for message_id, amount in received:
        if message_id in seen:
            continue
        seen.add(message_id)
        total += amount
    return total


network = Network(lost_requests=set(), lost_replies={1, 3})
send_at_least_once(network, [("don-1", 50), ("don-2", 50)])
print(network.received)
print("Cộng thẳng:", sum(amount for _, amount in network.received))
print("Bỏ trùng:", total_amount(network.received))
```

Kết quả:

```text
[('don-1', 50), ('don-1', 50), ('don-2', 50), ('don-2', 50)]
Cộng thẳng: 200
Bỏ trùng: 100
```

Bỏ trùng theo số tiền sẽ ra 50, vì hai đơn thật cùng giá 50. Phải có **id** riêng cho mỗi tin nhắn.

## Tự làm (You Do)

1. **`you_do_1_choose.py`** — viết hàm `count(received, message)` đếm số lần một tin xuất hiện. Chạy cả hai cách gửi `["X"]` với mạng mất xác nhận lần 1 và 2. Kết quả: `1`, `3`.
2. Với mỗi loại, chọn at-most-once hay at-least-once và nêu lý do: (a) vị trí tài xế cập nhật mỗi 2 giây; (b) yêu cầu hoàn tiền; (c) nhật ký lỗi của ứng dụng.
3. Bên gửi nhận được xác nhận rồi mới tắt máy. Bên nhận giữ tin trong bộ nhớ và mất điện. Tin có mất không? Xác nhận nên được gửi lúc nào?

# Lỗi hay gặp

## 1. Nghĩ hàng đợi tự lo hết

"Dùng RabbitMQ/Kafka rồi nên không bao giờ mất hay trùng." Vì sao sai: mức bảo đảm do **cách bạn cấu hình và viết consumer** quyết định. Xác nhận trước khi xử lý thì vẫn mất tin (bài 008). Cách sửa: hỏi rõ "hỏng ở đây thì sao?" cho từng bước.

## 2. Gửi lại mà không có id

Bên nhận không thể biết đó là bản trùng hay một yêu cầu mới giống hệt. Cách sửa: bên gửi tạo id **trước** lần gửi đầu và giữ nguyên qua mọi lần gửi lại.

## 3. Tin vào nhãn "exactly-once"

Consumer đọc từ Kafka rồi gọi API ngân hàng: chế độ exactly-once của Kafka không giúp gì cho lời gọi API. Cách sửa: vẫn phải xử lý trùng ở phía nhận cuối cùng.

# Tóm tắt

- Không có phản hồi thì không biết tin đã tới hay chưa.
- At-most-once có thể mất; at-least-once có thể trùng.
- Đúng một lần = giao ít nhất một lần + bỏ bản trùng.
- Mỗi tin nhắn cần một id cố định qua mọi lần gửi lại.

Bài tiếp theo: `008-ack-redelivery` — xác nhận đúng lúc và chuyện giao lại.
