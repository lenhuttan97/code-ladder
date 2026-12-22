---
title: "Một tin nhắn gồm gì"
track: queue/core
level: L0
prereqs:
  - tracks/queue/core/L0-beginner/002-producer-consumer
status: verified
scene3d: null
sources:
  - https://www.enterpriseintegrationpatterns.com/patterns/messaging/Message.html  # tin gồm header và body
  - https://www.enterpriseintegrationpatterns.com/patterns/messaging/CorrelationIdentifier.html  # câu trả lời mang id của câu hỏi
  - https://www.rabbitmq.com/tutorials/tutorial-six-python  # correlation_id trong thuộc tính của tin
  - https://docs.python.org/3/library/json.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tách một tin nhắn thành header và payload, xếp đúng từng thông tin.
- Tạo tin có id, loại và thời điểm, đổi sang JSON rồi đọc lại.
- Dùng correlation id để ghép câu trả lời với câu hỏi.
- Chỉ ra thứ không nên bỏ vào tin nhắn.

# Giải thích

Ở bài 002, nội dung tin chỉ là một địa chỉ email. Khi hàng đợi có nhiều loại việc, một dòng chữ không đủ: consumer cần biết đây là việc gì, tạo lúc nào, thuộc đơn nào.

## 1. Header và payload

Giống như một bưu kiện: bên ngoài có nhãn, bên trong có hàng.

- **Payload**: dữ liệu của công việc. Đơn số 501, hai ly trà.
- **Header**: thông tin *về* tin nhắn. Mã tin, loại, giờ tạo.

Cách xếp: chương trình chuyển tin hay ghi nhật ký cần tới nó mà không cần hiểu công việc thì để ở header. Chỉ người xử lý công việc mới cần thì để ở payload.

## 2. Bốn header hay gặp

| Header | Để làm gì |
|---|---|
| `id` | Mỗi tin một mã riêng, để tìm trong nhật ký và nhận ra tin trùng |
| `type` | Loại tin, ví dụ `order.created`; consumer dựa vào đó để chọn cách xử lý |
| `created_at` | Lúc tạo, ghi kèm múi giờ |
| `correlation_id` | Mã của tin **liên quan**, dùng khi trả lời hoặc khi nhiều tin thuộc một chuỗi việc |

Tên header do bạn chọn, mỗi phần mềm hàng đợi cũng có tên riêng. Điều quan trọng là cả hai bên hiểu giống nhau.

## 3. Tin nhắn đi dưới dạng chữ

Producer và consumer là hai chương trình khác nhau, có khi khác cả ngôn ngữ. Object trong bộ nhớ của bên này thì bên kia không đọc được. Vì vậy tin được đổi thành chữ, thường là **JSON**, rồi bên nhận đổi ngược lại.

# Ví dụ

`messages.py` tạo tin theo khuôn trên:

```python
import json
from datetime import datetime, timezone
from uuid import uuid4


def make_message(kind, payload, correlation_id=None, message_id=None, created_at=None):
    return {
        "headers": {
            "id": message_id or str(uuid4()),
            "type": kind,
            "created_at": created_at or datetime.now(timezone.utc).isoformat(),
            "correlation_id": correlation_id,
        },
        "payload": payload,
    }


def to_text(message):
    return json.dumps(message, ensure_ascii=False)
```

`uuid4()` sinh một mã ngẫu nhiên gần như không thể trùng. Trong các ví dụ, tôi truyền sẵn `m-1`, `m-2` để kết quả dễ đọc.

## Ví dụ mẫu (I Do): `demo.py`

```python
import json
from messages import make_message, to_text

message = make_message(
    "order.created",
    {"order_id": 501, "drink": "trà", "quantity": 2},
    message_id="m-1",
    created_at="2026-03-01T07:30:00+00:00",
)
text = to_text(message)
print("trên đường đi:", type(text).__name__, len(text), "ký tự")

received = json.loads(text)
print(json.dumps(received, ensure_ascii=False, indent=2))
if received["headers"]["type"] == "order.created":
    print("pha", received["payload"]["quantity"], received["payload"]["drink"])
```

Tôi để `order_id` trong payload, vì đó là dữ liệu của quán. `m-1` là mã của *tin nhắn*: nếu đơn 501 được sửa, sẽ có một tin khác, mã khác, nhưng vẫn `order_id` 501.

```text
trên đường đi: str 179 ký tự
{
  "headers": {
    "id": "m-1",
    "type": "order.created",
    "created_at": "2026-03-01T07:30:00+00:00",
    "correlation_id": null
  },
  "payload": {
    "order_id": 501,
    "drink": "trà",
    "quantity": 2
  }
}
pha 2 trà
```

Consumer xem `type` trước, đúng loại mình lo thì mới mở payload.

## Ví dụ mẫu, tiếp: câu trả lời về lộn xộn

Quầy hỏi giá hai món, gửi hai tin `m-1` (trà) và `m-2` (cà phê). Bên trả lời làm xong cà phê trước. Mỗi câu trả lời mang `correlation_id` là mã của câu hỏi (`correlation.py`):

```python
from messages import make_message

questions = [
    make_message("price.asked", {"drink": "trà"}, message_id="m-1"),
    make_message("price.asked", {"drink": "cà phê"}, message_id="m-2"),
]
# câu trả lời về không đúng thứ tự
replies = [
    make_message("price.answered", {"price": 25000}, correlation_id="m-2"),
    make_message("price.answered", {"price": 35000}, correlation_id="m-1"),
]

drink_by_id = {q["headers"]["id"]: q["payload"]["drink"] for q in questions}
for reply in replies:
    question_id = reply["headers"]["correlation_id"]
    print(question_id, drink_by_id[question_id], reply["payload"]["price"])
```

```text
m-2 cà phê 25000
m-1 trà 35000
```

Nhờ có mã, câu trả lời về theo thứ tự nào cũng ghép đúng. Tin trả lời vẫn có `id` riêng của nó; `correlation_id` là một trường khác.

## Cùng làm (We Do): tin "có người đăng ký"

Người dùng số 7, email `an@example.com`, vừa đăng ký. Điền chỗ trống:

```python
print(to_text(make_message(
    ____,
    {____: 7, "email": ____},
    message_id="m-9",
    created_at="2026-03-01T08:00:00+00:00",
)))
```

Gợi ý: tham số đầu là loại tin. Ta đặt tên loại theo việc *đã xảy ra*, như `order.created`.

Đáp án (`we_do.py`): `"user.registered"`, `"user_id"`, `"an@example.com"`.

```text
{"headers": {"id": "m-9", "type": "user.registered", "created_at": "2026-03-01T08:00:00+00:00", "correlation_id": null}, "payload": {"user_id": 7, "email": "an@example.com"}}
```

## Tự làm (You Do)

1. Header hay payload: (a) số lượng ly, (b) mã tin, (c) địa chỉ giao hàng, (d) loại tin, (e) giờ khách muốn nhận hàng, (f) giờ tạo tin?
2. Hộp thư có ba tin: tạo đơn 1, hủy đơn 1, tạo đơn 2. Viết vòng lặp in "pha đơn …" hoặc "bỏ đơn …" theo `type`. Kết quả (`you_do.py`):

```text
pha đơn 1
bỏ đơn 1
pha đơn 2
```

3. Viết tin `price.answered` trả lời cho câu hỏi có mã `m-42`, giá 30000. `correlation_id` là gì?

Đáp án câu 1 và 3 ở câu 2 và 4 của `quiz.md`.

# Lỗi hay gặp

## 1. Bỏ vào payload thứ JSON không hiểu

`broken_datetime.py` đặt một đối tượng `datetime` vào payload:

```text
TypeError: Object of type datetime is not JSON serializable
```

Vì sao: JSON chỉ có chữ, số, đúng/sai, `null`, danh sách và object. Cách sửa: đổi thành chữ bằng `.isoformat()`.

## 2. Hai bên đặt tên trường khác nhau

Producer ghi `id`, consumer đọc `order_id` (`broken_missing_field.py`):

```text
KeyError: 'order_id'
```

Lỗi hiện ở consumer, có khi nhiều giờ sau lúc gửi. Cách sửa: viết ra danh sách trường của từng loại tin, và cả hai bên theo đúng nó.

## 3. Ghép câu trả lời theo thứ tự về

`wrong_no_correlation.py` coi câu trả lời thứ nhất là của câu hỏi thứ nhất:

```text
trà 25000
cà phê 35000
```

Chương trình chạy bình thường, chỉ có giá là sai: trà 35000 bị ghi thành 25000. Cách sửa: ghép bằng `correlation_id`.

## 4. Nhét cả file hoặc mật khẩu vào tin

Ảnh 20 MB làm hàng đợi nặng và chậm. Mật khẩu thì ai đọc được hàng đợi hay nhật ký cũng thấy. Cách sửa: lưu file ở kho file rồi chỉ gửi đường dẫn; không gửi mật khẩu.

# Tóm tắt

- Header nói về tin nhắn, payload là dữ liệu của công việc.
- Header hay có: `id`, `type`, `created_at`, `correlation_id`.
- Tin đi dưới dạng chữ, thường là JSON; `datetime` phải đổi thành chuỗi.
- Câu trả lời mang mã của câu hỏi trong `correlation_id`.
- File lớn thì gửi đường dẫn; bí mật thì không gửi.

Bài tiếp theo: `004-sync-vs-async` — đo xem người dùng bớt chờ được bao lâu.
