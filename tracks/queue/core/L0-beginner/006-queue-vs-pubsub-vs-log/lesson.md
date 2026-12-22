---
title: "Queue, pub/sub và log"
track: queue/core
level: L0
prereqs:
  - tracks/queue/core/L0-beginner/005-queue-use-cases
status: verified
scene3d: null
sources:
  - https://www.enterpriseintegrationpatterns.com/patterns/messaging/PointToPointChannel.html  # một tin, một bên nhận
  - https://www.enterpriseintegrationpatterns.com/patterns/messaging/PublishSubscribeChannel.html  # mỗi bên đăng ký một bản
  - https://kafka.apache.org/intro  # tin không bị xóa sau khi đọc, giữ theo thời hạn cấu hình
  - https://www.rabbitmq.com/docs/streams  # RabbitMQ cũng có log: stream, đọc không xóa
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Nói mỗi kiểu kênh giao tin cho ai và giữ tin bao lâu.
- Đoán ai nhận được gì khi có hai bên nhận, hoặc một bên vào muộn.
- Chọn queue, pub/sub hay log cho một yêu cầu và nêu lý do.

# Giải thích

Từ bài 002 đến giờ, mỗi tin về tay **một** consumer rồi biến mất. Nhưng có lúc cả kho, kế toán và báo cáo đều cần biết "đơn 1 đã trả tiền". Bài này so ba kiểu kênh bằng hai câu hỏi: *ai nhận?* và *đọc xong tin còn không?*

## 1. Queue: chia việc

Mỗi tin về **một** bên nhận, lấy xong là hết. Tên khác: point-to-point. Giống như dây kẹp đơn ở quán: ai rảnh thì lấy một đơn, đơn đó không còn trên dây.

## 2. Pub/sub: báo tin

**Publish/subscribe**, nói tắt là pub/sub: ai đã **đăng ký** (subscribe) thì được một **bản riêng** của mỗi tin. Giống như nhóm chat của lớp: cô nhắn một lần, cả lớp cùng nhận. Ai vào nhóm sau thì không có tin cũ.

## 3. Log: cuốn sổ ghi chép

**Log** ở đây là một danh sách tin chỉ ghi thêm vào cuối. Đọc xong tin **vẫn còn đó**. Mỗi bên đọc tự nhớ mình đọc tới đâu, gọi là **vị trí** (offset). Vì vậy bên vào muộn đọc được từ đầu, và ai đọc sai thì lùi lại đọc tiếp.

Tin không ở lại mãi mãi: hệ thống giữ theo thời hạn bạn đặt, ví dụ 7 ngày. Kafka là sản phẩm nổi tiếng nhất theo kiểu này.

## 4. Bảng so sánh

| | Queue | Pub/sub | Log |
|---|---|---|---|
| Ai nhận một tin | Một bên | Mọi bên đã đăng ký | Mọi bên muốn đọc |
| Đọc xong | Biến mất | Bản của bên đó biến mất | Vẫn còn tới hết thời hạn |
| Vào muộn | Nhận tin còn chờ | Lỡ tin cũ | Đọc lại được từ đầu |
| Hợp với | Chia việc | Báo cho nhiều bên | Lịch sử, tính lại, nhiều bên đọc |

Đây là ba *kiểu*, không phải ba sản phẩm. RabbitMQ làm được queue, pub/sub, và có cả stream là một dạng log. Kafka là log, nhưng một nhóm consumer cùng đọc thì cũng chia việc được như queue.

# Ví dụ

`channels.py` có ba lớp nhỏ, chạy trong bộ nhớ, đủ để thấy khác biệt:

```python
from collections import deque


class WorkQueue:
    """Each message goes to one receiver, then it is gone."""

    def __init__(self):
        self.waiting = deque()

    def send(self, message):
        self.waiting.append(message)

    def receive(self):
        return self.waiting.popleft() if self.waiting else None


class PubSub:
    """Each subscriber gets its own copy, from the moment it subscribes."""

    def __init__(self):
        self.inboxes = {}

    def subscribe(self, name):
        self.inboxes[name] = []

    def publish(self, message):
        for inbox in self.inboxes.values():
            inbox.append(message)


class Log:
    """Messages stay in order; each reader remembers its own position."""

    def __init__(self):
        self.records = []
        self.positions = {}

    def append(self, message):
        self.records.append(message)

    def read(self, reader):
        start = self.positions.get(reader, 0)
        self.positions[reader] = len(self.records)
        return self.records[start:]
```

Để ý ba chỗ: `popleft` lấy ra là mất; `publish` chép tin vào **từng** hộp thư; `read` không xóa gì, chỉ dời vị trí.

## Ví dụ mẫu (I Do): cùng một chuyện, ba kiểu kênh

**Queue** (`demo.py`, phần đầu): ba đơn, An và Bình cùng pha.

```text
# queue: ba đơn, hai người pha
An nhận đơn 1
Bình nhận đơn 2
An nhận đơn 3
Bình nhận None
```

Không đơn nào bị pha hai lần. Đúng thứ tôi cần khi chia việc.

**Pub/sub**: kho và kế toán đăng ký trước. Báo cáo chỉ đăng ký sau khi tin thứ nhất đã phát.

```text
# pub/sub: một tin, ai đăng ký cũng có bản riêng
kho ['đơn 1 đã trả tiền', 'đơn 2 đã trả tiền']
kế toán ['đơn 1 đã trả tiền', 'đơn 2 đã trả tiền']
báo cáo ['đơn 2 đã trả tiền']
```

Kho và kế toán có đủ hai tin. Báo cáo lỡ tin đầu và không có cách nào lấy lại.

**Log**: kho đọc hai lần, báo cáo tới cuối mới đọc lần đầu.

```text
# log: tin ở lại, mỗi người đọc giữ vị trí của mình
kho đọc ['đơn 1 đã trả tiền']
kho đọc ['đơn 2 đã trả tiền']
báo cáo đọc ['đơn 1 đã trả tiền', 'đơn 2 đã trả tiền']
```

- Lần hai kho chỉ nhận phần mới, nhờ vị trí đã nhớ.
- Báo cáo vào muộn mà vẫn có đủ hai tin.

## Cùng làm (We Do): tính lại doanh thu

Chương trình thống kê đọc các khoản bán từ log. Sau đó phát hiện công thức sai, cần tính lại từ đầu. Điền chỗ trống:

```python
log = Log()
for sale in [30, 25, 40]:
    log.____(sale)

print("tổng lần đầu", sum(log.read("thống kê")))
log.append(10)
print("phần mới", log.read(____))
log.positions["thống kê"] = ____
print("tính lại từ đầu", sum(log.read("thống kê")))
```

Trước khi xem kết quả, đoán ba con số.

Gợi ý: vị trí của tin đầu tiên trong danh sách là mấy?

Đáp án (`we_do.py`): `append`, `"thống kê"`, `0`.

```text
tổng lần đầu 95
phần mới [10]
tính lại từ đầu 105
```

Với queue thì không tính lại được, vì các tin đã bị lấy đi.

## Tự làm (You Do)

1. Đoán kết quả rồi chạy `you_do.py`: một queue có "ảnh 1", "ảnh 2" được nhận ba lần; một pub/sub phát "giảm giá", rồi An đăng ký, rồi phát "mở cửa muộn".

```text
['ảnh 1', 'ảnh 2', None]
{'An': ['mở cửa muộn']}
```

2. Chọn kiểu kênh: (a) 500 video cần đổi định dạng, có 4 máy; (b) khi giá đổi, trang web, ứng dụng và màn hình tại quán đều phải biết ngay; (c) lưu mọi lượt bấm để tháng sau đội dữ liệu phân tích theo cách chưa nghĩ ra.
3. Với (b), thêm yêu cầu: màn hình tại quán hay mất mạng 10 phút, có mạng lại phải biết giá mới. Pub/sub trong bài còn đủ không?

Đáp án ở câu 5 và 6 của `quiz.md`.

# Lỗi hay gặp

## 1. Dùng queue để báo tin cho nhiều bên

`wrong_queue_for_events.py`: kho và kế toán cùng nhận từ một queue.

```text
kho nhận đơn 1 đã trả tiền
kế toán nhận None
```

Kế toán không biết đơn 1 đã trả tiền. Khi chạy thật, mỗi bên nhận được khoảng một nửa số tin, rất khó lần ra. Cách sửa: pub/sub, hoặc mỗi bên một queue riêng.

## 2. Dùng pub/sub để chia việc

`wrong_pubsub_for_work.py`: hai worker cùng đăng ký.

```text
worker 1 làm: gửi thư cho An
worker 2 làm: gửi thư cho An
```

An nhận hai lá thư. Cách sửa: hai worker cùng lấy từ **một** queue.

## 3. "Kafka là queue nhanh hơn"

Lấy tin từ Kafka không xóa tin. Người quen với queue thường ngạc nhiên khi thấy tin cũ vẫn còn, hoặc khi đọc lại từ đầu và xử lý trùng. Nghĩ đúng: đó là một cuốn sổ, và bạn quản lý chỗ đang đọc.

## 4. "Log giữ mọi thứ mãi mãi"

Hết thời hạn thì tin cũ bị bỏ. Muốn giữ lâu hơn thì đặt thời hạn dài hơn, hoặc chép sang nơi lưu trữ khác.

# Tóm tắt

- Queue: một tin, một người làm, xong là hết. Dùng để chia việc.
- Pub/sub: ai đăng ký cũng có bản riêng; vào muộn thì lỡ. Dùng để báo tin.
- Log: tin ở lại, mỗi bên nhớ vị trí của mình, đọc lại được. Dùng khi cần lịch sử.
- Đó là kiểu kênh, không phải tên sản phẩm; một sản phẩm có thể làm được nhiều kiểu.

Bài tiếp theo: `007-delivery-guarantees` — tin nhắn có thể mất hoặc tới hai lần không.
