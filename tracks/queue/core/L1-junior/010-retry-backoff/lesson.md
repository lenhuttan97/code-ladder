---
title: "Retry, backoff và jitter"
track: queue/core
level: L1
prereqs:
  - tracks/queue/core/L1-junior/008-ack-redelivery
status: verified
scene3d: null
sources:
  - https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/  # vì sao retry gây quá tải, backoff, jitter
  - https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/  # full jitter
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Phân loại lỗi tạm thời và lỗi vĩnh viễn.
- Viết retry có giới hạn số lần.
- Tính lịch chờ tăng gấp đôi, có trần.
- Giải thích jitter giải quyết vấn đề gì.

# Giải thích

Bài 008: việc hỏng thì tin được giao lại. Nhưng giao lại **ngay**, **mãi mãi**, cho **mọi** loại lỗi là cách nhanh nhất để biến một trục trặc nhỏ thành sự cố lớn.

## 1. Lỗi nào đáng thử lại

| | Ví dụ | Làm gì |
|---|---|---|
| **Tạm thời** | mất mạng, máy chủ quá tải (503), quá giờ | thử lại |
| **Vĩnh viễn** | email sai định dạng, thiếu trường, 404 | dừng ngay, đưa ra chỗ riêng (bài 011) |

Thử lại một lỗi vĩnh viễn 5 lần chỉ tốn 5 lần công. Thao tác được thử lại phải idempotent (bài 009), vì lần "hỏng" có thể đã thành công một phần.

## 2. Giới hạn số lần

Luôn có mức tối đa, ví dụ 5 lần. Quá mức thì chuyển tin sang dead letter, đừng vứt.

## 3. Exponential backoff

Dịch vụ đang quá tải mà ai cũng gọi lại ngay thì nó không gượng dậy được. **Backoff** là chờ lâu dần: 1, 2, 4, 8 giây, ... công thức `base * 2 ** (attempt - 1)`. Đặt **trần** (ví dụ 60 giây) để không thành hàng giờ.

## 4. Jitter

Một nghìn client cùng lỗi lúc 10:00:00. Backoff giống nhau thì tất cả cùng gọi lại đúng 10:00:01, rồi 10:00:03: từng đợt sóng. **Jitter** thêm ngẫu nhiên để trải chúng ra. Cách đơn giản và hiệu quả là **full jitter**: chờ một khoảng ngẫu nhiên từ 0 tới mức backoff.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả. Dùng lại `broker.py` với đồng hồ giả; `reject(message, delay=...)` trả tin lại hàng sau một khoảng chờ.

## Ví dụ mẫu (I Do): `retry.py`

Dịch vụ email hỏng tới giây thứ 5 rồi hoạt động lại. Một tin gửi tới địa chỉ sai thì luôn hỏng.

```python
from broker import Broker

MAX_ATTEMPTS = 5


class TemporaryError(Exception):
    pass


class PermanentError(Exception):
    pass


def backoff(attempt, base=1, cap=60):
    return min(cap, base * 2 ** (attempt - 1))


def send_email(address, now):
    if "@" not in address:
        raise PermanentError("địa chỉ sai")
    if now < 5:
        raise TemporaryError("dịch vụ quá tải")


def consume(broker):
    while len(broker) > 0:
        message = broker.receive()
        if message is None:
            broker.wait(1)
            continue
        label = f"giây {broker.now}: {message.body} lần {message.deliveries}"
        try:
            send_email(message.body, broker.now)
        except PermanentError as error:
            print(label, "- bỏ:", error)
            broker.ack(message)
        except TemporaryError as error:
            if message.deliveries == MAX_ATTEMPTS:
                print(label, "- hết lượt")
                broker.ack(message)
            else:
                delay = backoff(message.deliveries)
                print(label, f"- {error}, chờ {delay} giây")
                broker.reject(message, delay=delay)
        else:
            print(label, "- xong")
            broker.ack(message)


if __name__ == "__main__":
    print("Lịch chờ:", [backoff(attempt) for attempt in range(1, 9)])
    broker = Broker()
    broker.send("lan@example.com")
    broker.send("sai-dia-chi")
    consume(broker)
```

Kết quả:

```text
Lịch chờ: [1, 2, 4, 8, 16, 32, 60, 60]
giây 0: lan@example.com lần 1 - dịch vụ quá tải, chờ 1 giây
giây 0: sai-dia-chi lần 1 - bỏ: địa chỉ sai
giây 1: lan@example.com lần 2 - dịch vụ quá tải, chờ 2 giây
giây 3: lan@example.com lần 3 - dịch vụ quá tải, chờ 4 giây
giây 7: lan@example.com lần 4 - xong
```

Vì sao viết thế này?

- Hai loại ngoại lệ riêng, nên chỗ quyết định thử lại không phải đoán từ nội dung thông báo.
- Trong lúc tin đầu chờ, tin sau vẫn được làm. Trả tin về hàng **kèm độ trễ** tốt hơn là `sleep` trong consumer.
- `min(cap, ...)` chặn lịch chờ ở 60.
- `sai-dia-chi` chỉ thử một lần. Bỏ hẳn như ở đây là chưa tốt; bài 011 cất nó lại.

## Cùng làm (We Do): `we_do_jitter.py`

Yêu cầu: 1000 client cùng hỏng ở giây 0, dịch vụ chịu được 100 lời gọi mỗi giây. So số lời gọi dồn vào giây đông nhất, khi có và không có jitter, ở lần thử thứ 5 (backoff 16 giây).

Điền các chỗ trống. Gợi ý: full jitter là một số ngẫu nhiên từ đâu tới đâu?

```python
def busiest_second(delays):
    counts = Counter(int(delay) for delay in delays)
    return ____

same = [backoff(5) for _ in range(1000)]
spread = [rng.uniform(____, ____) for _ in range(1000)]
```

Đáp án (`we_do_jitter.py`):

```python
import random
from collections import Counter

from retry import backoff


def busiest_second(delays):
    counts = Counter(int(delay) for delay in delays)
    return max(counts.values())


rng = random.Random(10)
same = [backoff(5) for _ in range(1000)]
spread = [rng.uniform(0, backoff(5)) for _ in range(1000)]
print("Không jitter:", busiest_second(same))
print("Có jitter dưới 100:", busiest_second(spread) < 100)
```

Kết quả:

```text
Không jitter: 1000
Có jitter dưới 100: True
```

1000 lời gọi trải ra 16 giây, trung bình khoảng 63 mỗi giây, trong sức chịu của dịch vụ. Không jitter thì cả 1000 rơi vào cùng một giây và dịch vụ lại sập.

## Tự làm (You Do)

1. **`you_do_1_total_wait.py`** — tổng thời gian chờ tối đa qua 6 lần thử (tức 5 khoảng chờ), base 2, trần 20. Kết quả: `50`.
2. **`you_do_2_classify.py`** — viết `should_retry(status)` cho mã HTTP: thử lại với 429 và 5xx. Thử 200, 404, 429, 503. Kết quả: `False False True True`.
3. Ứng dụng gọi dịch vụ A, A gọi B, B gọi C. Tầng nào cũng thử 3 lần. C hỏng thì nó nhận bao nhiêu lời gọi cho một yêu cầu? Nên thử lại ở mấy tầng?

# Lỗi hay gặp

## 1. Thử lại ngay lập tức

Đoạn này dùng hết 5 lượt trong tích tắc (`wrong_no_wait.py`):

```python
from retry import TemporaryError, send_email

now = 0
for attempt in range(1, 6):
    try:
        send_email("lan@example.com", now)
    except TemporaryError:
        continue
print(f"Thử {attempt} lần, vẫn ở giây {now}, email chưa gửi")
```

Kết quả:

```text
Thử 5 lần, vẫn ở giây 0, email chưa gửi
```

Vì sao: dịch vụ cần 5 giây để hồi phục, mà 5 lượt đã hết ở giây 0. Cách sửa: backoff.

## 2. Thử lại mọi ngoại lệ

`except Exception: retry` thử lại cả lỗi gõ sai tên biến. Cách sửa: chỉ bắt loại lỗi biết là tạm thời; còn lại coi là vĩnh viễn.

## 3. Thử lại ở mọi tầng

Ba tầng, mỗi tầng 3 lần: dịch vụ cuối nhận tới 27 lời gọi. Cách sửa: thử lại ở **một** tầng, thường là tầng gần chỗ hỏng nhất hoặc ở consumer.

# Tóm tắt

- Chỉ thử lại lỗi tạm thời, và chỉ với thao tác idempotent.
- Luôn có số lần tối đa.
- Chờ gấp đôi mỗi lần, có trần, cộng jitter.
- Trả tin về hàng kèm độ trễ, không ngủ trong consumer.

Bài tiếp theo: `011-dead-letter` — nơi để những tin đã hết lượt.
