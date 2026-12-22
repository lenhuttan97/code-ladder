---
title: "Producer và consumer"
track: queue/core
level: L0
prereqs:
  - tracks/queue/core/L0-beginner/001-why-queue
status: verified
scene3d: null
sources:
  - https://www.enterpriseintegrationpatterns.com/patterns/messaging/PointToPointChannel.html  # mỗi tin chỉ một bên nhận lấy được
  - https://www.rabbitmq.com/tutorials/tutorial-two-python  # nhiều worker chia nhau một hàng đợi
  - https://sqlite.org/lang_returning.html  # DELETE … RETURNING, từ SQLite 3.35
  - https://docs.python.org/3/library/sqlite3.html  # tham số autocommit, từ Python 3.12
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Viết producer gửi tin nhắn và consumer lấy tin nhắn ra xử lý.
- Giải thích vì sao lấy tin phải kèm xóa tin trong cùng một bước.
- Chạy hai consumer trên một hàng đợi và đoán tin nào về tay ai.

# Giải thích

Bài 001 nói máy chủ ghi việc vào hàng đợi, chương trình khác lấy ra làm. Bài này viết cả hai chương trình đó.

## 1. Hai vai

- **Producer** (bên gửi): bỏ tin nhắn vào hàng đợi rồi đi làm việc khác.
- **Consumer** (bên nhận): lấy từng tin ra và xử lý. Consumer làm việc nền còn hay gọi là **worker**.

Hai bên không gọi nhau, chỉ cùng biết **tên hàng đợi**. Vì vậy producer gửi được cả khi consumer đang tắt, và bạn viết lại consumer bằng ngôn ngữ khác mà producer không hay biết.

## 2. Hàng đợi của bài này là một bảng SQLite

RabbitMQ và Kafka là phần mềm hàng đợi chuyên dụng, có track riêng. Ở đây ta dùng thứ bạn đã biết: một bảng trong file `queue.db`. Mỗi hàng của bảng là một tin nhắn. `simple_queue.py` có ba hàm:

```python
import sqlite3


def connect(path="queue.db"):
    db = sqlite3.connect(path, autocommit=True)
    db.execute(
        "CREATE TABLE IF NOT EXISTS messages ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, queue TEXT NOT NULL, body TEXT NOT NULL)"
    )
    return db


def send(db, queue, body):
    db.execute("INSERT INTO messages (queue, body) VALUES (?, ?)", (queue, body))


def receive(db, queue):
    """Take the oldest message out of the queue; None when it is empty."""
    rows = db.execute(
        "DELETE FROM messages WHERE id = "
        "(SELECT id FROM messages WHERE queue = ? ORDER BY id LIMIT 1) "
        "RETURNING body",
        (queue,),
    ).fetchall()
    return rows[0][0] if rows else None
```

- `send` là một câu `INSERT`. `id` tăng dần nên cho biết tin nào vào trước.
- `receive` tìm tin có `id` nhỏ nhất, **xóa nó và trả về nội dung** trong cùng một câu lệnh. `RETURNING` là phần giúp `DELETE` trả về hàng vừa xóa.
- Hàng đợi trống thì `receive` trả về `None`.

## 3. Vì sao lấy và xóa phải là một bước

Nếu đọc trước rồi mới xóa, có một khoảng trống ở giữa. Consumer thứ hai có thể đọc đúng tin đó trong khoảng ấy, và khách nhận hai lá thư. Gộp thành một câu lệnh thì cơ sở dữ liệu bảo đảm mỗi tin chỉ về tay một consumer.

# Ví dụ

Cần Python 3.12 trở lên.

## Ví dụ mẫu (I Do): gửi thư chào

`producer.py` đóng vai trang web, có ba người vừa đăng ký:

```python
from simple_queue import connect, send

db = connect()
for email in ["an@example.com", "binh@example.com", "chi@example.com"]:
    send(db, "welcome_email", email)
    print("đã gửi vào hàng đợi:", email)
```

`consumer.py` là chương trình riêng, lấy cho tới khi hết:

```python
from simple_queue import connect, receive

db = connect()
while True:
    email = receive(db, "welcome_email")
    if email is None:
        print("hàng đợi trống, dừng")
        break
    print("gửi thư chào tới", email)
```

Tôi kiểm tra `None` **trước** khi dùng `email`, vì hàng đợi trống là chuyện bình thường, không phải lỗi. Consumer thật không dừng khi trống mà chờ một chút rồi hỏi lại; bản này dừng để bạn thấy kết quả.

Chạy lần lượt (`demo.sh`):

```text
$ python3 producer.py
đã gửi vào hàng đợi: an@example.com
đã gửi vào hàng đợi: binh@example.com
đã gửi vào hàng đợi: chi@example.com
$ python3 consumer.py
gửi thư chào tới an@example.com
gửi thư chào tới binh@example.com
gửi thư chào tới chi@example.com
hàng đợi trống, dừng
$ python3 consumer.py
hàng đợi trống, dừng
```

- Producer chạy xong và tắt trước khi consumer bật. Tin nhắn vẫn còn, vì chúng nằm trong file `queue.db`.
- Thứ tự nhận đúng thứ tự gửi.
- Chạy consumer lần hai thì không còn gì: tin đã lấy là biến mất khỏi hàng.

## Ví dụ mẫu, tiếp: hai consumer chia việc

Một consumer làm không kịp thì bật thêm. `two_consumers.py` gửi năm ảnh rồi cho A và B thay phiên lấy:

```text
A nhận anh-1.jpg
B nhận anh-2.jpg
A nhận anh-3.jpg
B nhận anh-4.jpg
A nhận anh-5.jpg
B nhận None
```

Mỗi ảnh chỉ về một người, không ai phải chia trước. Tôi cho A và B thay phiên để kết quả dễ đọc. Ngoài thực tế ai rảnh trước thì lấy trước, nên thứ tự sẽ lộn xộn hơn.

## Cùng làm (We Do): bếp quán nước

Gửi ba đơn vào hàng `kitchen`, rồi lấy ra pha cho tới khi hết. Điền chỗ trống:

```python
from simple_queue import connect, receive, send

db = connect()
for order in ["trà", "cà phê", "nước cam"]:
    ____(db, "kitchen", ____)

while (order := ____(db, ____)) is not ____:
    print("pha", order)
print("hết đơn")
```

`:=` vừa gán vừa dùng luôn giá trị, nên vòng lặp lấy một tin rồi kiểm tra ngay.

Gợi ý: `receive` trả về gì khi hàng trống? Hai bên phải thống nhất điều gì?

Đáp án (`we_do.py`): `send`, `order`, `receive`, `"kitchen"`, `None`.

```text
pha trà
pha cà phê
pha nước cam
hết đơn
```

## Tự làm (You Do)

Trước mỗi lần chạy, xóa file `queue.db` để bắt đầu từ hàng trống.

1. Gửi "trà" vào `kitchen`, "in hóa đơn" vào `cashier`, "cà phê" vào `kitchen`. Lấy hai lần từ `cashier`, một lần từ `kitchen`. Đoán ba dòng kết quả rồi chạy `you_do_1.py`.
2. Producer gửi các số từ 1 đến 4. Consumer cộng lại và in tổng. Nhớ rằng nội dung tin là chữ, không phải số. Đáp án: `you_do_2.py`, in `tổng 10`.
3. Chạy `producer.py` hai lần rồi mới chạy `consumer.py`. Có bao nhiêu dòng "gửi thư chào"? Vì sao?

# Lỗi hay gặp

## 1. Đọc mà không xóa

`wrong_read_only.py` dùng `SELECT` rồi quên `DELETE`:

```text
gửi thư chào tới an@example.com
gửi thư chào tới an@example.com
```

An nhận hai lá thư, và sẽ nhận mãi. Vì sao: tin vẫn là tin đầu hàng. Cách sửa: dùng `receive`, lấy và xóa trong một câu lệnh.

## 2. Hai bên dùng hai tên hàng đợi

`wrong_queue_name.py` gửi vào `welcome_email`, nhận từ `welcome_emails`:

```text
None
```

Không có báo lỗi nào; consumer chỉ thấy hàng trống, còn tin thật nằm đợi mãi. Cách sửa: đặt tên hàng vào một hằng số dùng chung.

## 3. Không kiểm tra hàng trống

`broken_empty.py` dùng luôn kết quả của `receive`:

```text
AttributeError: 'NoneType' object has no attribute 'lower'
```

Cách sửa: kiểm tra `if email is None` trước.

## 4. Tưởng rằng lấy ra là an toàn

Consumer lấy tin, tin bị xóa, rồi máy mất điện trước khi thư được gửi. Tin đó mất hẳn. Hàng đợi của bài này chấp nhận rủi ro đó; bài `008-ack-redelivery` sẽ sửa.

# Tóm tắt

- Producer gửi, consumer nhận; hai bên chỉ cần thống nhất tên hàng đợi.
- Tin nằm trong hàng cho tới khi có người lấy, kể cả khi producer đã tắt.
- Lấy và xóa phải là một bước, để mỗi tin chỉ về một consumer.
- Thêm consumer thì việc tự được chia.
- Hàng trống là bình thường: kiểm tra `None`.

Bài tiếp theo: `003-message-anatomy` — một tin nhắn nên chứa những gì.
