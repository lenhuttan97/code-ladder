---
title: "Tiến hóa schema: đổi tin nhắn mà không làm hỏng consumer cũ"
track: queue/core
level: L3
prereqs:
  - tracks/queue/core/L3-senior/021-event-driven-architecture
status: verified
scene3d: null
sources:
  - https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html
  - https://protobuf.dev/programming-guides/proto3/#updating
  - https://avro.apache.org/docs/1.12.0/specification/#schema-resolution
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt tương thích ngược và tương thích xuôi, và nói ai được triển khai trước.
2. Phân loại một thay đổi là an toàn hay phá vỡ.
3. Đổi tên một trường qua ba bước mà không phải dừng hệ thống.
4. Đọc được tin nhắn cũ nhiều năm bằng cách nâng phiên bản từng bước.

# Giải thích

Đổi tên một hàm thì sửa mọi nơi gọi trong một commit. Tin nhắn thì khác:

- người gửi và người nhận được triển khai vào lúc khác nhau;
- tin nhắn **cũ** vẫn nằm trong hàng đợi, hoặc trong kho sự kiện nhiều năm.

Nên trong một thời gian, phiên bản cũ và mới phải sống chung.

## Hai chiều tương thích

| | Nghĩa | Cần khi |
|---|---|---|
| **Ngược** (backward) | Consumer **mới** đọc được tin nhắn **cũ** | Nâng cấp consumer trước; đọc lại lịch sử |
| **Xuôi** (forward) | Consumer **cũ** đọc được tin nhắn **mới** | Nâng cấp producer trước |

Không biết ai triển khai trước thì cần cả hai.

## Quy tắc ngắn

- Thêm trường **có giá trị mặc định**: an toàn hai chiều.
- Người đọc **bỏ qua** trường lạ và dùng mặc định cho trường thiếu.
- Không đổi kiểu, không đổi nghĩa, không dùng lại tên cũ cho việc khác.

**Schema registry** là dịch vụ giữ các phiên bản cấu trúc và từ chối bản mới nếu nó phá vỡ quy tắc. Định dạng Avro và Protobuf có sẵn quy tắc này; với JSON, bạn tự giữ.

# Ví dụ

## Ví dụ mẫu (I Do)

### Thêm trường tùy chọn

`versions.py` có consumer cũ và mới:

```python
"""Readers of an 'order placed' message, written at different times."""


def read_v1(message):
    """The old consumer. It was written strictly, and nobody dares to touch it."""
    return f"order {message['id']}: {message['total']}"


def read_v2(message):
    """The new consumer: knows about currency, still accepts messages without it."""
    return f"order {message['id']}: {message['total']} {message.get('currency', 'VND')}"
```

`demo.py` thử cả bốn tổ hợp:

```python
from versions import read_v1, read_v2

old_message = {"id": 1, "total": 50000}
new_message = {"id": 2, "total": 20, "currency": "USD"}

for reader in (read_v1, read_v2):
    for message in (old_message, new_message):
        print(reader.__name__, "->", reader(message))
```

```
read_v1 -> order 1: 50000
read_v1 -> order 2: 20
read_v2 -> order 1: 50000 VND
read_v2 -> order 2: 20 USD
```

Không tổ hợp nào hỏng. Nhưng nhìn kỹ dòng thứ hai: consumer cũ in `order 2: 20`, trong khi đó là 20 **USD**. Đúng cấu trúc không có nghĩa là đúng nghiệp vụ. Trước khi gửi đơn USD, phải chắc mọi consumer quan tâm tới tiền đã hiểu `currency`.

### Kiểm tra tự động

`compatibility.py` là một schema registry tí hon:

```python
"""A small schema registry check. Schema: {field: {"type": str, "default": ...}}."""


def can_read(reader, writer):
    """Problems a consumer with schema `reader` has with messages written with `writer`."""
    problems = []
    for name, field in reader.items():
        if name not in writer:
            if "default" not in field:
                problems.append(f"{name}: missing and has no default")
        elif writer[name]["type"] != field["type"]:
            problems.append(f"{name}: {writer[name]['type']} instead of {field['type']}")
    return problems


def check(old, new):
    return {
        "backward (new consumer, old messages)": can_read(new, old),
        "forward (old consumer, new messages)": can_read(old, new),
    }


V1 = {"id": {"type": "int"}, "total": {"type": "int"}}
CHANGES = {
    "add optional field": V1 | {"currency": {"type": "string", "default": "VND"}},
    "add required field": V1 | {"currency": {"type": "string"}},
    "remove field": {"id": {"type": "int"}},
    "change type": V1 | {"total": {"type": "string"}},
}

if __name__ == "__main__":
    for name, schema in CHANGES.items():
        print(name)
        for direction, problems in check(V1, schema).items():
            print("  ", direction + ":", problems or "ok")
```

```
add optional field
   backward (new consumer, old messages): ok
   forward (old consumer, new messages): ok
add required field
   backward (new consumer, old messages): ['currency: missing and has no default']
   forward (old consumer, new messages): ok
remove field
   backward (new consumer, old messages): ok
   forward (old consumer, new messages): ['total: missing and has no default']
change type
   backward (new consumer, old messages): ['total: int instead of string']
   forward (old consumer, new messages): ['total: string instead of int']
```

| Thay đổi | Ngược | Xuôi |
|---|---|---|
| Thêm trường có mặc định | được | được |
| Thêm trường bắt buộc | hỏng | được |
| Bỏ trường | được | hỏng |
| Đổi kiểu | hỏng | hỏng |

### Đổi tên qua ba bước

Đổi thẳng `total` thành `amount` thì consumer cũ chết ngay (`broken_rename.py`):

```
old consumer: KeyError: 'total'
```

`rename_in_steps.py` làm theo cách **mở rộng, chuyển, thu hẹp**, giống bài `database/core#020`:

```python
"""Rename total -> amount without stopping anybody: expand, migrate, contract."""


def old_consumer(message):
    return message["total"]


def new_consumer(message):
    return message["amount"] if "amount" in message else message["total"]


PRODUCERS = {
    "1. start": lambda value: {"total": value},
    "2. expand: send both": lambda value: {"total": value, "amount": value},
    "3. contract: only new": lambda value: {"amount": value},
}


def works(consumer, message):
    try:
        return consumer(message) == 20
    except KeyError:
        return False


for name, producer in PRODUCERS.items():
    message = producer(20)
    print(f"{name:<24} old consumer: {works(old_consumer, message)}, new consumer: {works(new_consumer, message)}")
```

```
1. start                 old consumer: True, new consumer: True
2. expand: send both     old consumer: True, new consumer: True
3. contract: only new    old consumer: False, new consumer: True
```

Chỉ sang bước 3 khi **mọi** consumer cũ đã nâng cấp **và** tin nhắn cũ đã qua hết. Bước 2 có thể kéo dài hàng tháng.

## Cùng làm (We Do): được hay không?

Điền "được" hoặc "hỏng" cho consumer **cũ** đọc tin nhắn mới:

| Thay đổi ở producer | Consumer cũ |
|---|---|
| Thêm `note` mà consumer không biết | ____ |
| `total` từ số `20` thành chuỗi `"20"` | ____ |
| Bỏ `phone`, consumer đọc bằng `message.get("phone", "")` | ____ |
| Bỏ `id` | ____ |

Gợi ý: consumer có **cần** trường đó không, và khi thiếu thì nó làm gì?

Đáp án: được, hỏng, được, hỏng. Trường có mặc định ngay từ đầu thì sau này bỏ được.

## Tự làm (You Do)

1. Viết test: trong bốn thay đổi của `compatibility.py`, chỉ một loại an toàn hai chiều.
2. Kho sự kiện có tin nhắn phiên bản 1, 2, 3. Viết `upcast(message)` đưa mọi bản về phiên bản mới nhất.
3. Bạn cần đổi `total` từ đồng sang phần trăm của đồng. Tên và kiểu giữ nguyên. Vì sao đây là thay đổi nguy hiểm nhất?

Lời giải bài 1 nằm trong `test_schema.py`. Lời giải bài 2 (`upcast.py`):

```python
"""Exercise 2: bring every stored version to the newest one, one small step at a time."""


def v1_to_v2(message):
    return message | {"version": 2, "currency": "VND"}


def v2_to_v3(message):
    first, _, last = message["customer"].partition(" ")
    rest = {key: value for key, value in message.items() if key != "customer"}
    return rest | {"version": 3, "first_name": first, "last_name": last}


STEPS = {1: v1_to_v2, 2: v2_to_v3}
LATEST = 3


def upcast(message):
    version = message.get("version", 1)
    if version > LATEST:
        raise ValueError(f"version {version} is newer than this program")
    while version < LATEST:
        message = STEPS[version](message)
        version = message["version"]
    return message


if __name__ == "__main__":
    print(upcast({"id": 1, "total": 5, "customer": "Lan Tran"}))
```

```
{'id': 1, 'total': 5, 'version': 3, 'currency': 'VND', 'first_name': 'Lan', 'last_name': 'Tran'}
```

Mỗi bước chỉ biết hai phiên bản liền nhau, nên thêm bản 4 chỉ cần viết thêm `v3_to_v4`. Phần còn lại của chương trình chỉ thấy phiên bản mới nhất.

Lời giải bài 3 là lỗi số 1 dưới đây.

# Lỗi hay gặp

## 1. Giữ tên, đổi nghĩa

```python
from compatibility import V1, check

print("registry says:", check(V1, V1))
message_before = {"id": 1, "total": 50000}
message_after = {"id": 2, "total": 5000000}
print("consumer adds up:", message_before["total"] + message_after["total"], "(dong and hundredths of a dong)")
```

```
registry says: {'backward (new consumer, old messages)': [], 'forward (old consumer, new messages)': []}
consumer adds up: 5050000 (dong and hundredths of a dong)
```

Vì sao: không công cụ nào phát hiện được. Kiểu vẫn là số nguyên, và báo cáo sai 100 lần.

Sửa: nghĩa mới thì **tên mới**, như `total_cents`, rồi đi qua ba bước.

## 2. Consumer từ chối trường lạ

Kiểm tra dữ liệu quá chặt, như `additionalProperties: false`, khiến producer thêm một trường vô hại cũng làm consumer dừng.

Sửa: chỉ kiểm tra những trường mình dùng.

## 3. Tăng số phiên bản cho mọi thay đổi

Topic `orders.v7` với bảy consumer ở bảy phiên bản khó quản hơn một topic được mở rộng cẩn thận.

Sửa: chỉ tạo topic mới khi thật sự phải phá vỡ. Khi đó gửi song song cả hai, chuyển dần consumer, rồi tắt cái cũ vào một ngày đã báo trước.

# Tóm tắt

- Cũ và mới luôn sống chung một thời gian.
- Ngược: consumer mới, tin nhắn cũ. Xuôi: consumer cũ, tin nhắn mới.
- Thêm trường có mặc định là thay đổi an toàn hai chiều.
- Đổi tên qua ba bước: gửi cả hai, chuyển consumer, bỏ cái cũ.
- Nghĩa mới thì tên mới.

Bài tiếp theo: `025-choosing-a-queue`, chọn broker theo nhu cầu.
