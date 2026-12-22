---
title: "Đồng bộ và bất đồng bộ"
track: queue/core
level: L0
prereqs:
  - tracks/queue/core/L0-beginner/002-producer-consumer
status: verified
scene3d: null
sources:
  - https://www.enterpriseintegrationpatterns.com/patterns/messaging/RequestReply.html  # hỏi và trả lời qua hai kênh, chờ hoặc nhận sau
  - https://docs.python.org/3/library/queue.html  # put, get, task_done, join
  - https://docs.python.org/3/library/threading.html  # daemon thread dừng đột ngột khi chương trình thoát
  - https://learn.microsoft.com/en-us/azure/architecture/patterns/asynchronous-request-reply  # trả mã việc rồi cho hỏi trạng thái
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đo thời gian người dùng chờ khi gọi trực tiếp và khi gửi qua hàng đợi.
- Phân biệt "người dùng chờ bao lâu" và "việc mất bao lâu".
- Lấy kết quả của một việc bất đồng bộ bằng mã việc.
- Nêu điều mất đi khi chuyển từ đồng bộ sang bất đồng bộ.

# Giải thích

Bài 001 nói hàng đợi giúp người dùng khỏi chờ. Bài này đo bằng đồng hồ thật.

## 1. Hai cách nhờ việc

- **Đồng bộ** (synchronous): gọi rồi đứng chờ tới khi có kết quả. Giống như gọi điện: bạn giữ máy cho tới khi người kia trả lời xong.
- **Bất đồng bộ** (asynchronous): gửi yêu cầu rồi làm việc khác. Giống như nhắn tin: gửi xong cất máy, câu trả lời tới lúc nào hay lúc đó.

Lời gọi hàm bình thường là đồng bộ. Gửi qua hàng đợi là bất đồng bộ.

## 2. Worker chạy song song

Để đo trong một file, bài này dùng `queue.Queue` của Python (hàng đợi trong bộ nhớ) và một **thread**. Có thể hiểu thread là một người làm thứ hai trong cùng chương trình, chạy song song với phần chính. Bạn chỉ cần biết bốn lệnh:

| Lệnh | Nghĩa |
|---|---|
| `jobs.put(x)` | gửi vào hàng, đi tiếp ngay |
| `jobs.get()` | lấy một tin; hàng trống thì đứng chờ |
| `jobs.task_done()` | báo đã làm xong một tin |
| `jobs.join()` | đứng chờ tới khi mọi tin được báo xong |

Hệ thống thật đặt worker ở chương trình riêng như bài 002. Thời gian chờ có cùng ý nghĩa.

## 3. Khi vẫn cần kết quả

Thư chào thì gửi rồi quên được. Nhưng nếu người dùng nhờ làm báo cáo, họ cần nhận lại nó. Cách làm hay gặp:

1. Máy chủ gửi yêu cầu vào hàng đợi và trả về ngay một **mã việc**, ví dụ `r-1`.
2. Worker làm xong thì lưu kết quả theo mã đó.
3. Người dùng (hoặc trang web) hỏi lại bằng mã: "đang làm" hay đã có kết quả.

# Ví dụ

Hai việc chậm được giả lập bằng `time.sleep(0.3)`, tức là đứng yên 0,3 giây (`tasks.py`):

```python
import time


def send_email(user):
    time.sleep(0.3)


def make_avatar(user):
    time.sleep(0.3)
```

## Ví dụ mẫu (I Do): đo cách đồng bộ

```python
import time
from tasks import make_avatar, send_email


def register(user):
    send_email(user)
    make_avatar(user)
    return "đăng ký xong"


start = time.perf_counter()
print(register("An"))
print(f"An chờ {time.perf_counter() - start:.1f} giây")
```

`perf_counter()` là đồng hồ bấm giờ: lấy lúc sau trừ lúc trước. `:.1f` in một chữ số thập phân.

```text
đăng ký xong
An chờ 0.6 giây
```

0,3 + 0,3: An chờ đủ cả hai việc.

## Ví dụ mẫu, tiếp: đo cách bất đồng bộ

```python
import queue
import threading
import time
from tasks import make_avatar, send_email

jobs = queue.Queue()


def worker():
    while True:
        task, user = jobs.get()
        task(user)
        print(f"  worker xong {task.__name__}")
        jobs.task_done()


def register(user):
    jobs.put((send_email, user))
    jobs.put((make_avatar, user))
    return "đăng ký xong"


threading.Thread(target=worker, daemon=True).start()

start = time.perf_counter()
print(register("An"))
print(f"An chờ {time.perf_counter() - start:.1f} giây")
jobs.join()
print(f"mọi việc xong sau {time.perf_counter() - start:.1f} giây")
```

`register` chỉ còn hai lệnh `put`. Tôi bấm giờ hai lần: khi An nhận được câu trả lời, và khi worker làm xong hết.

```text
đăng ký xong
An chờ 0.0 giây
  worker xong send_email
  worker xong make_avatar
mọi việc xong sau 0.6 giây
```

- An chờ gần như 0 giây.
- Hai việc vẫn mất tổng cộng 0,6 giây, **không nhanh hơn chút nào**.
- Dòng "An chờ" in ra *trước* các dòng của worker: câu trả lời tới khi việc chưa làm.

Số trên máy bạn có thể lệch 0,1.

## Ví dụ mẫu, tiếp: hỏi kết quả bằng mã

`reply.py` nhờ làm báo cáo `r-1` rồi hỏi hai lần, một lần ngay lập tức, một lần sau khi worker xong:

```python
requests.put("r-1")
print("hỏi lần 1:", reports.get("r-1", "đang làm"))
requests.join()
print("hỏi lần 2:", reports.get("r-1", "đang làm"))
```

```text
hỏi lần 1: đang làm
hỏi lần 2: 120 đơn
```

`reports.get("r-1", "đang làm")` trả về "đang làm" khi chưa có kết quả, nên hỏi sớm không gây lỗi.

## Cùng làm (We Do): nhận đơn và pha nước

Mỗi ly pha mất 0,2 giây, có ba đơn, một người pha. Đo thời gian nhận đơn và thời gian pha hết. Phần `worker` đã có sẵn. Điền chỗ trống:

```python
start = time.perf_counter()
for order in ["trà", "cà phê", "nước cam"]:
    jobs.____(order)
print(f"nhận đơn hết {time.perf_counter() - ____:.1f} giây")
jobs.____()
print(f"pha hết {time.perf_counter() - start:.1f} giây")
```

Trước khi chạy, đoán hai con số.

Gợi ý: lệnh nào đứng chờ tới khi mọi tin được báo xong?

Đáp án (`we_do.py`): `put`, `start`, `join`.

```text
nhận đơn hết 0.0 giây
pha hết 0.6 giây
```

## Tự làm (You Do)

1. Trong `we_do.py`, thêm một đơn thứ tư. Con số nào đổi, đổi thành bao nhiêu?
2. Bật hai worker: gọi dòng `threading.Thread(…).start()` hai lần. Với bốn đơn, "pha hết" còn khoảng bao nhiêu giây? Đoán rồi chạy.
3. Bỏ dòng `jobs.join()` trong `async_demo.py`. Dòng nào của kết quả biến mất, vì sao?
4. Với mỗi việc, chọn đồng bộ hay bất đồng bộ, và nếu bất đồng bộ thì có cần mã việc không: (a) kiểm tra mật khẩu, (b) xuất file Excel 100 nghìn dòng, (c) ghi lại lượt xem trang.

Đáp án ở câu 5–8 của `quiz.md`.

# Lỗi hay gặp

## 1. Đọc kết quả khi việc chưa xong

`broken_read_too_early.py` gửi yêu cầu rồi đọc `reports["r-1"]` ngay:

```text
KeyError: 'r-1'
```

Vì sao: `put` trả về lập tức, worker còn đang làm. Cách sửa: coi "chưa có" là một trạng thái bình thường, như `reply.py`.

## 2. Chương trình thoát, việc mất theo

`wrong_exit_early.py` gửi việc rồi kết thúc luôn. Kết quả chỉ có một dòng:

```text
đăng ký xong
```

Không có "đã gửi thư cho An", cũng không có báo lỗi. Vì sao: hàng đợi nằm trong bộ nhớ, và thread `daemon=True` dừng theo chương trình. Cách sửa ở đây: `jobs.join()` trước khi thoát. Cách sửa thật: dùng hàng đợi nằm ngoài chương trình, như bài 002 hoặc RabbitMQ.

## 3. Báo thành công cho việc chưa làm

Bản đồng bộ mà gửi thư lỗi thì người dùng thấy lỗi ngay. Bản bất đồng bộ đã trả lời "xong" từ trước, lỗi chỉ worker biết. Cách sửa: ghi lại lỗi, cho người dùng xem trạng thái, và làm lại (bài `010-retry-backoff`).

## 4. Chuyển việc nhanh sang hàng đợi

Đọc tên một người dùng mất vài phần nghìn giây. Đưa qua hàng đợi thì chậm hơn, vì thêm gửi, lấy và hỏi lại. Chỉ chuyển khi việc đủ chậm và người dùng không cần kết quả ngay.

# Tóm tắt

- Đồng bộ: chờ kết quả. Bất đồng bộ: gửi rồi đi tiếp.
- Hàng đợi giảm thời gian **chờ**, không giảm thời gian **làm**. Muốn làm nhanh hơn thì thêm worker.
- Cần kết quả thì trả mã việc, cho hỏi lại sau.
- Đổi lại: lỗi hiện ra muộn, phải có trạng thái "đang làm".

Bài tiếp theo: `005-queue-use-cases` — tập quyết định khi nào nên dùng hàng đợi.
