---
title: "Mini-project: job gửi email không mất, không trùng"
track: queue/core
level: L1
prereqs:
  - tracks/queue/core/L1-junior/009-idempotency
  - tracks/queue/core/L1-junior/010-retry-backoff
  - tracks/queue/core/L1-junior/011-dead-letter
status: verified
scene3d: null
sources:
  - https://www.rabbitmq.com/tutorials/tutorial-two-python  # hàng công việc, ack
  - https://microservices.io/patterns/communication-style/idempotent-consumer.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Ghép ack, idempotency, retry và dead letter vào một consumer.
- Đặt mỗi quyết định ở đúng một chỗ trong code.
- Kiểm tra consumer bằng cách cố ý gây từng loại hỏng.
- Nêu chỗ còn hở khi việc nằm ngoài cơ sở dữ liệu.

# Giải thích

Bài này khép lại L1. Khách đăng ký xong thì hệ thống gửi email chào mừng. Trang web không chờ email, nó chỉ đặt một tin vào hàng đợi.

## 1. Những chuyện có thể hỏng

| Chuyện | Xử lý bằng | Bài |
|---|---|---|
| consumer chết giữa chừng | ack sau khi xong | 008 |
| tin giao hai lần | nhớ id đã gửi | 009 |
| dịch vụ email quá tải | thử lại, backoff | 010 |
| địa chỉ sai | dead letter | 011 |
| hết lượt thử | dead letter | 011 |

## 2. Thứ tự các bước

```
nhận tin → đã gửi rồi? → gửi → nhớ id → ack
              | rồi: ack       | tạm thời: trả lại, chờ
                               | vĩnh viễn hoặc hết lượt: dead letter, ack
```

## 3. Khe hở còn lại

Gửi email và nhớ id là hai việc ở hai hệ thống, không chung transaction được. Chết đúng giữa hai việc đó thì khách nhận hai email. Hai lựa chọn:

- nhớ id **sau** khi gửi: thỉnh thoảng trùng,
- nhớ id **trước** khi gửi: thỉnh thoảng mất.

Với email chào mừng, trùng dễ chấp nhận hơn mất. Thu hẹp thêm bằng cách gửi kèm khóa cho dịch vụ email, nếu họ hỗ trợ bỏ trùng.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do), bước 1: consumer

File `email_job.py`:

```python
from broker import Broker

MAX_ATTEMPTS = 4


class TemporaryError(Exception):
    pass


class PermanentError(Exception):
    pass


class EmailJob:
    def __init__(self, queue, dead_letters, send_email):
        self.queue = queue
        self.dead_letters = dead_letters
        self.send_email = send_email
        self.sent_ids = set()

    def handle_next(self):
        """Handle one message. Return what happened, or None when nothing is due."""
        message = self.queue.receive()
        if message is None:
            return None
        if message.id in self.sent_ids:
            self.queue.ack(message)
            return "trùng, bỏ qua"
        try:
            self.send_email(message.body)
        except TemporaryError as error:
            if message.deliveries < MAX_ATTEMPTS:
                delay = 2 ** (message.deliveries - 1)
                self.queue.reject(message, delay=delay)
                return f"thử lại sau {delay} giây"
            return self._bury(message, f"hết lượt: {error}")
        except PermanentError as error:
            return self._bury(message, str(error))
        self.sent_ids.add(message.id)
        self.queue.ack(message)
        return "đã gửi"

    def _bury(self, message, reason):
        self.dead_letters.send({"id": message.id, "body": message.body, "reason": reason})
        self.queue.ack(message)
        return "dead letter"

    def run(self, log=print):
        while len(self.queue) > 0:
            result = self.handle_next()
            if result is None:
                self.queue.wait(1)
            else:
                log(f"giây {self.queue.now}: {result}")
```

Vì sao viết thế này?

- `send_email` được đưa vào từ ngoài, nên khi kiểm tra ta đưa bản giả biết hỏng theo ý mình.
- Mọi đường đi đều kết thúc bằng đúng một trong hai: `ack` hoặc `reject`. Đọc từng `return` để kiểm tra điều này.
- `_bury` gửi sang DLQ trước, ack sau.
- `handle_next` xử lý một tin và trả lời bằng một câu, dễ kiểm tra hơn vòng lặp vô tận.
- `sent_ids` nằm trong bộ nhớ để bài ngắn gọn; hệ thống thật lưu trong cơ sở dữ liệu như bài 009.

## Bước 2: gây từng loại hỏng

File `check_job.py`:

```python
from broker import Broker
from email_job import EmailJob, PermanentError, TemporaryError

inbox = []


def flaky_email(address):
    if "@" not in address:
        raise PermanentError("địa chỉ sai")
    if queue.now < 2:
        raise TemporaryError("quá tải")
    inbox.append(address)


queue, dead_letters = Broker(), Broker()
queue.send("lan@example.com", id="dk-1")
queue.send("sai-dia-chi", id="dk-2")
queue.send("lan@example.com", id="dk-1", delay=5)
EmailJob(queue, dead_letters, flaky_email).run()

print("Hộp thư:", inbox)
print("Dead letter:", dead_letters.receive().body)
assert inbox.count("lan@example.com") == 1
```

Kết quả:

```text
giây 0: thử lại sau 1 giây
giây 0: dead letter
giây 1: thử lại sau 2 giây
giây 3: đã gửi
giây 5: trùng, bỏ qua
Hộp thư: ['lan@example.com']
Dead letter: {'id': 'dk-2', 'body': 'sai-dia-chi', 'reason': 'địa chỉ sai'}
```

Một lần chạy đi qua cả bốn nhánh. Trang web gửi tin `dk-1` hai lần (bấm đúp nút đăng ký), khách vẫn nhận một email.

## Cùng làm (We Do): `we_do_outage.py`

Yêu cầu: dịch vụ email chết hẳn. Kiểm tra rằng sau đúng `MAX_ATTEMPTS` lần thử, tin nằm trong DLQ và hàng chính trống.

Điền các chỗ trống. Gợi ý: cần đếm số lần dịch vụ được gọi.

```python
calls = 0


def broken_email(address):
    global calls
    ____
    raise ____("mất kết nối")


job.run(log=lambda line: None)
print("Số lần gọi:", calls)
print("Hàng chính:", ____, "- lý do:", dead_letters.receive().body[____])
```

Đáp án (`we_do_outage.py`):

```python
from broker import Broker
from email_job import EmailJob, TemporaryError

calls = 0


def broken_email(address):
    global calls
    calls += 1
    raise TemporaryError("mất kết nối")


queue, dead_letters = Broker(), Broker()
queue.send("minh@example.com")
job = EmailJob(queue, dead_letters, broken_email)
job.run(log=lambda line: None)
print("Số lần gọi:", calls)
print("Hàng chính:", len(queue), "- lý do:", dead_letters.receive().body["reason"])
```

Kết quả:

```text
Số lần gọi: 4
Hàng chính: 0 - lý do: hết lượt: mất kết nối
```

Không có giới hạn, `run` sẽ không bao giờ kết thúc.

## Tự làm (You Do)

1. **`you_do_1_crash.py`** — mô phỏng khe hở ở mục 3: gửi email xong thì chết trước khi nhớ id. Đếm email khách nhận sau khi tin được giao lại. Kết quả: `2`.
2. **`you_do_2_redrive.py`** — địa chỉ sai được sửa thành `hoa@example.com`. Đưa tin từ DLQ về hàng chính với nội dung đã sửa và **giữ nguyên id**. Kết quả: `đã gửi`, `['hoa@example.com']`.
3. **`you_do_3_stats.py`** — đếm kết quả theo loại (đã gửi, dead letter, ...) bằng tham số `log`. Với hai địa chỉ đúng, một sai, dịch vụ luôn tốt. Kết quả: `{'đã gửi': 2, 'dead letter': 1}`.

# Lỗi hay gặp

## 1. Có nhánh không ack cũng không reject

Thêm `if message.body == "": return "bỏ"` ở đầu mà quên ack: tin nằm ở trạng thái đang xử lý, hết hạn lại được giao, và `run` không bao giờ dừng. Cách sửa: mọi `return` phải đi kèm `ack` hoặc `reject`.

## 2. Đánh dấu đã gửi trước khi gửi

Chuyển `self.sent_ids.add(...)` lên trước `send_email`: lần thử lại thấy id đã có nên bỏ qua, email không bao giờ tới. Cách sửa: đánh dấu sau khi gửi thành công.

## 3. Bỏ trùng theo địa chỉ email

Khách đăng ký, hủy, rồi đăng ký lại sẽ không nhận email lần hai. Cách sửa: dùng id của **sự kiện** đăng ký.

# Tóm tắt

- Mỗi loại hỏng có một cách xử lý, đặt ở một chỗ trong consumer.
- Mọi đường đi kết thúc bằng ack hoặc reject.
- Đưa phụ thuộc vào từ ngoài để cố ý gây lỗi khi kiểm tra.
- Việc ngoài cơ sở dữ liệu luôn còn khe hở; chọn trùng hay mất cho phù hợp.

Đây là bài cuối L1. Làm với broker thật: `queue/rabbitmq` hoặc `queue/kafka`.
