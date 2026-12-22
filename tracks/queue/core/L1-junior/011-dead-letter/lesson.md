---
title: "Dead letter queue"
track: queue/core
level: L1
prereqs:
  - tracks/queue/core/L1-junior/010-retry-backoff
status: verified
scene3d: null
sources:
  - https://www.enterpriseintegrationpatterns.com/patterns/messaging/DeadLetterChannel.html
  - https://www.rabbitmq.com/docs/dlx  # dead letter exchange
  - https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html  # maxReceiveCount, redrive
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Giải thích "tin độc" làm tắc hàng đợi thế nào.
- Chuyển tin hỏng sang hàng đợi riêng kèm lý do.
- Sửa nguyên nhân rồi đưa tin trở lại hàng chính.
- Nêu những gì cần theo dõi ở dead letter queue.

# Giải thích

Bài 010 có hai chỗ ta đành bỏ tin: lỗi vĩnh viễn và hết lượt thử. Bỏ đi là mất dữ liệu. Để lại thì nó quay vòng mãi.

## 1. Tin độc

**Tin độc** (poison message) là tin làm consumer hỏng **mỗi lần** xử lý. Ở hàng đợi giữ đúng thứ tự, một tin độc đứng đầu chặn mọi tin phía sau. Ở hàng thường, nó chiếm công của consumer và làm nhật ký đầy lỗi.

## 2. Dead letter queue

**DLQ** là một hàng đợi khác, dành cho tin không xử lý được. Chuyển tin sang đó kèm:

- nội dung gốc **y nguyên**,
- lý do lỗi,
- số lần đã thử, thời điểm, tên hàng gốc.

Hàng chính chạy tiếp. Tin hỏng không mất, và có đủ thông tin để điều tra.

Broker thường có sẵn tính năng này: RabbitMQ có dead letter exchange, Amazon SQS có số lần nhận tối đa. Tự làm trong consumer thì linh hoạt hơn vì ghi được lý do cụ thể.

## 3. Đưa trở lại

**Redrive** là đưa tin từ DLQ về hàng chính, **sau khi** đã sửa nguyên nhân: sửa code consumer, hoặc sửa dữ liệu. Đưa lại mà chưa sửa gì thì chúng quay về DLQ. Vì tin có thể đã làm được một phần, consumer phải idempotent.

## 4. Phải có người nhìn

DLQ không ai xem thì chỉ là thùng rác chậm. Đặt cảnh báo khi số tin trong DLQ lớn hơn 0, và biết ai chịu trách nhiệm.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `dead_letter.py`

Consumer tính tiền từ tin JSON. Một tin hỏng cú pháp, một tin thiếu trường `price`.

```python
import json

from broker import Broker


def total(body):
    order = json.loads(body)
    return order["price"] * order["quantity"]


def consume(main, dead_letters, handle):
    results = []
    while (message := main.receive()) is not None:
        try:
            results.append(handle(message.body))
        except (ValueError, KeyError) as error:
            dead_letters.send({
                "body": message.body,
                "reason": f"{type(error).__name__}: {error}",
                "attempts": message.deliveries,
            })
        main.ack(message)
    return results


def demo_queues():
    main, dead_letters = Broker(), Broker()
    for body in [
        '{"price": 5000, "quantity": 2}',
        "{hỏng",
        '{"quantity": 3}',
        '{"price": 12000, "quantity": 1}',
    ]:
        main.send(body)
    return main, dead_letters


if __name__ == "__main__":
    main, dead_letters = demo_queues()
    print("Kết quả:", consume(main, dead_letters, total))
    print("Hàng chính còn", len(main), "- dead letter có", len(dead_letters))
    while (letter := dead_letters.receive()) is not None:
        print(letter.body["reason"].split(":")[0], "|", letter.body["body"])
```

Kết quả:

```text
Kết quả: [10000, 12000]
Hàng chính còn 0 - dead letter có 2
JSONDecodeError | {hỏng
KeyError | {"quantity": 3}
```

Vì sao viết thế này?

- Tin thứ tư vẫn được xử lý: hai tin hỏng không chặn được nó.
- Gửi sang DLQ **trước**, ack sau. Chết ở giữa thì tin có ở cả hai nơi, chấp nhận được; làm ngược lại thì tin có thể mất.
- `body` giữ nguyên chuỗi gốc, không phải bản đã đọc dở. Muốn xử lý lại thì phải có đúng thứ ban đầu.
- Chỉ bắt `ValueError` và `KeyError`, hai lỗi do **dữ liệu**. Mất kết nối cơ sở dữ liệu thì không được đưa vào DLQ mà phải thử lại; nếu không, một sự cố 5 phút sẽ đẩy cả hàng đợi sang đây.

`(message := main.receive())` vừa gán vừa trả về giá trị để so với `None`.

## Cùng làm (We Do): `we_do_redrive.py`

Yêu cầu: nhóm quyết định thiếu `price` thì coi là 0 (hàng tặng). Sửa hàm xử lý, đưa **chỉ** các tin lỗi `KeyError` về hàng chính, tin còn lại giữ trong DLQ.

Điền các chỗ trống. Gợi ý: gửi thứ gì về hàng chính, cả gói thông tin lỗi hay nội dung gốc?

```python
def redrive(dead_letters, main, reason):
    kept = []
    while (letter := dead_letters.receive()) is not None:
        if letter.body["reason"].startswith(reason):
            main.send(____)
            ____
        else:
            kept.append(letter)
    for letter in kept:
        dead_letters.____(letter)
```

Đáp án (`we_do_redrive.py`):

```python
import json

from dead_letter import consume, demo_queues, total


def redrive(dead_letters, main, reason):
    kept = []
    while (letter := dead_letters.receive()) is not None:
        if letter.body["reason"].startswith(reason):
            main.send(letter.body["body"])
            dead_letters.ack(letter)
        else:
            kept.append(letter)
    for letter in kept:
        dead_letters.reject(letter)


def total_with_gifts(body):
    order = json.loads(body)
    return order.get("price", 0) * order["quantity"]


if __name__ == "__main__":
    main, dead_letters = demo_queues()
    consume(main, dead_letters, total)
    redrive(dead_letters, main, "KeyError")
    print("Hàng chính:", len(main), "- dead letter:", len(dead_letters))
    print("Kết quả:", consume(main, dead_letters, total_with_gifts))
    print("Dead letter còn:", len(dead_letters))
```

Kết quả:

```text
Hàng chính: 1 - dead letter: 1
Kết quả: [0]
Dead letter còn: 1
```

`{hỏng` ở lại: không code nào sửa được nó, phải hỏi bên gửi. Trả các tin giữ lại **sau** vòng lặp, vì trả ngay thì `receive` lại lấy đúng chúng và lặp mãi.

## Tự làm (You Do)

1. **`you_do_1_max_attempts.py`** — consumer luôn hỏng với lỗi tạm thời. Cho thử lại tối đa 3 lần rồi mới chuyển sang DLQ, ghi số lần đã thử. Kết quả: `1 3` (số tin trong DLQ, số lần thử).
2. **`you_do_2_report.py`** — đếm tin trong DLQ theo loại lỗi. Với các lý do `KeyError: 'price'`, `KeyError: 'id'`, `JSONDecodeError: ...`. Kết quả: `{'KeyError': 2, 'JSONDecodeError': 1}`.
3. Viết ba câu cho sổ tay trực: khi có cảnh báo DLQ, người trực xem gì trước, khi nào redrive, khi nào được xóa?

# Lỗi hay gặp

## 1. Đưa mọi lỗi vào DLQ

Cơ sở dữ liệu nghỉ 5 phút, 10 nghìn tin tốt đổ sang DLQ. Cách sửa: lỗi tạm thời thì thử lại với backoff; chỉ lỗi vĩnh viễn hoặc hết lượt mới chuyển.

## 2. Redrive khi chưa sửa nguyên nhân

Đoạn này đi một vòng rồi về chỗ cũ (`wrong_redrive.py`):

```python
from dead_letter import consume, demo_queues, total
from we_do_redrive import redrive

main, dead_letters = demo_queues()
consume(main, dead_letters, total)
before = len(dead_letters)
redrive(dead_letters, main, "KeyError")
consume(main, dead_letters, total)
print("Trước:", before, "- sau:", len(dead_letters))
```

Kết quả:

```text
Trước: 2 - sau: 2
```

Vì sao: vẫn dùng `total` cũ. Cách sửa: sửa code hoặc dữ liệu trước, thử với **một** tin, rồi mới đưa lại tất cả.

## 3. DLQ không ai xem

Ba tháng sau phát hiện 40 nghìn đơn chưa xử lý. Cách sửa: cảnh báo khi DLQ khác rỗng.

# Tóm tắt

- Tin độc hỏng mỗi lần; để nguyên thì chặn hoặc quay vòng.
- DLQ giữ nội dung gốc, lý do, số lần thử. Gửi sang DLQ trước, ack sau.
- Chỉ dành cho lỗi vĩnh viễn hoặc hết lượt.
- Sửa nguyên nhân rồi mới redrive; luôn có cảnh báo.

Bài tiếp theo: `012-project-email-job` — ghép ack, idempotency, retry và dead letter.
