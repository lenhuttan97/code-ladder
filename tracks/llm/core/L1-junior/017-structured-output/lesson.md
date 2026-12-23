---
title: "Đầu ra có cấu trúc: JSON theo schema"
track: llm/core
level: L1
prereqs:
  - tracks/llm/core/L1-junior/016-prompting-in-code
status: verified
scene3d: null
sources:
  - https://platform.claude.com/docs/en/build-with-claude/structured-outputs
  - https://platform.claude.com/docs/en/build-with-claude/structured-outputs/schema-rules  # schema được hỗ trợ và ràng buộc không được API ép (đọc 2026-12-23)
  - https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting  # stop_reason phải kiểm tra trước khi đọc JSON (đọc 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Khai báo schema bằng Pydantic và nhận kết quả đã phân tích bằng `messages.parse`.
2. Kiểm tra `stop_reason` và kiểm tra giá trị trước khi dùng.
3. Xử lý câu trả lời sai bằng một số lần sửa có giới hạn.
4. Giải thích vì sao đúng schema chưa phải đúng sự thật.

# Giải thích

Ở `016-prompting-in-code`, `classify` phải lọc câu trả lời lạ. Khi cần nhiều trường một lúc, dặn bằng lời không đủ: mô hình có thể thêm lời dẫn, thiếu trường, hoặc đổi tên trường, và code phía sau sẽ hỏng.

**JSON Schema** mô tả hình dạng của một đối tượng JSON: trường nào, kiểu gì, giá trị nào. **Structured outputs** gửi schema đó trong `output_config.format`, và API ép câu trả lời theo nó. Với Python, bạn viết một lớp Pydantic; `client.messages.parse(..., output_format=Lop)` tự đổi thành schema, gửi đi và trả `response.parsed_output`.

## Những gì API không ép

- Ràng buộc số (`minimum`, `maximum`) và độ dài chuỗi không được ép. SDK chuyển chúng vào `description` để mô hình đọc, rồi **tự kiểm tra** ở phía bạn.
- Không có `oneOf`, không có schema đệ quy; object phải có `additionalProperties: false`.
- Câu trả lời bị cắt (`max_tokens`) hoặc bị từ chối (`refusal`) có thể không đúng schema. Chỉ đọc JSON khi `stop_reason` là `end_turn`.

## Đúng hình dạng khác đúng nội dung

Schema bảo đảm `order_id` là chuỗi, không bảo đảm mã đó có thật. Cho phép `null` khi dữ liệu có thể thiếu, để mô hình khỏi phải bịa, và đối chiếu lại bằng code.

Output trong bài đến từ server giả `fake_claude.py`: câu trả lời viết sẵn, không có bước ép schema nào. Nó cho thấy code của bạn gửi gì và phản ứng ra sao. Cài: `pip install -r requirements.txt`.

# Ví dụ

## Ví dụ mẫu (I Do): tin nhắn thành phiếu hỗ trợ

`schema.py`:

```python
from typing import Literal

from pydantic import BaseModel, Field


class Ticket(BaseModel):
    category: Literal["shipping", "return", "other"]
    priority: int = Field(ge=1, le=5)
    order_id: str | None  # tin nhắn không có mã đơn thì null, đừng bắt mô hình bịa
```

`extract.py`:

```python
import json

import anthropic

from fake_claude import FakeClaude
from schema import Ticket

MODEL = "claude-haiku-5-5"
MESSAGE = "Đơn DH-1042 trễ 5 ngày rồi, mình cần gấp!"
REPLY = '{"category": "shipping", "priority": 4, "order_id": "DH-1042"}'


def extract(client: anthropic.Anthropic, text: str) -> Ticket:
    response = client.messages.parse(
        model=MODEL,
        max_tokens=500,
        messages=[{"role": "user", "content": f"Đọc tin nhắn và tạo phiếu:\n{text}"}],
        output_format=Ticket,
    )
    if response.stop_reason != "end_turn":
        raise RuntimeError(f"câu trả lời không dùng được: {response.stop_reason}")
    return response.parsed_output


if __name__ == "__main__":
    with FakeClaude([REPLY]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        ticket = extract(client, MESSAGE)

    print(ticket)
    print("Ưu tiên cao:", ticket.priority >= 4)
    schema = fake.requests[0]["body"]["output_config"]["format"]["schema"]
    print(json.dumps(schema["properties"]["priority"], ensure_ascii=False))
    print("bắt buộc:", schema["required"], "| additionalProperties:", schema["additionalProperties"])
```

```
category='shipping' priority=4 order_id='DH-1042'
Ưu tiên cao: True
{"type": "integer", "title": "Priority", "description": "{maximum: 5, minimum: 1}"}
bắt buộc: ['category', 'priority', 'order_id'] | additionalProperties: False
```

- `Literal` thành `enum` trong schema: chỉ ba nhãn.
- `order_id: str | None` cho phép thiếu.
- Ràng buộc `ge`, `le` hiện ra trong `description`, không phải `minimum` hay `maximum`.
- Kiểm tra `stop_reason` đứng trước mọi việc dùng kết quả. Với câu trả lời bị cắt, `parse` còn ném lỗi sớm hơn, như ở mục Lỗi hay gặp.

## Sửa khi sai

`repair.py` dùng `create` để tự kiểm tra, rồi gửi lỗi trở lại cho mô hình. `anthropic.transform_schema` làm cùng phép biến đổi mà `parse` làm.

```python
def extract_with_repair(client: anthropic.Anthropic, text: str, attempts: int = 2) -> Ticket | None:
    """Sai thì gửi lại lỗi cho mô hình, tối đa `attempts` lần; hết lượt trả None."""
    messages = [{"role": "user", "content": f"Đọc tin nhắn và tạo phiếu:\n{text}"}]
    for _ in range(attempts):
        response = client.messages.create(
            model=MODEL,
            max_tokens=500,
            messages=messages,
            output_config={"format": {"type": "json_schema",
                                      "schema": anthropic.transform_schema(Ticket)}},
        )
        if response.stop_reason != "end_turn":
            return None
        answer = "".join(b.text for b in response.content if b.type == "text")
        try:
            return Ticket.model_validate_json(answer)
        except ValidationError as problem:
            print("Sai:", problem.errors()[0]["loc"], problem.errors()[0]["msg"])
            messages += [
                {"role": "assistant", "content": response.content},
                {"role": "user", "content": f"JSON chưa đúng: {problem}. Trả lại JSON đã sửa."},
            ]
    return None
```

```
Sai: ('priority',) Input should be less than or equal to 5
Kết quả: category='shipping' priority=5 order_id='DH-1042' (2 request)
Sai: ('priority',) Input should be less than or equal to 5
Sai: ('priority',) Input should be less than or equal to 5
Kết quả: None (2 request)
```

Số lần thử có trần. Hết lượt thì trả `None` để chuyển cho người xử lý, không đoán.

## Cùng làm (We Do): đọc an toàn

```python
def parse_ticket(stop_reason: str, answer: str) -> Ticket | None:
    if stop_reason != "____":
        return None
    try:
        return Ticket.____(answer)
    except ____:
        return None
```

Gợi ý: kiểm tra lý do dừng trước, rồi để Pydantic kiểm tra phần còn lại.

Đáp án: `end_turn`, `model_validate_json`, `ValidationError`.

## Tự làm (You Do)

1. `Contact`: lớp Pydantic có `name` bắt buộc và `phone` có thể `null`.
2. `order_id_is_grounded(ticket, message)`: mã đơn hoặc là `None`, hoặc xuất hiện trong tin nhắn.
3. `object_schema(fields)`: từ `{"name": "string", ...}` tạo JSON Schema đúng luật ở trên.

Lời giải:

`answers.py`:

```python
"""Lời giải phần Tự làm."""
import json

from pydantic import BaseModel, ValidationError

from schema import Ticket


class Contact(BaseModel):
    name: str
    phone: str | None


def parse_ticket(stop_reason: str, answer: str) -> Ticket | None:
    if stop_reason != "end_turn":
        return None
    try:
        return Ticket.model_validate_json(answer)
    except ValidationError:
        return None


def order_id_is_grounded(ticket: Ticket, message: str) -> bool:
    return ticket.order_id is None or ticket.order_id in message


def object_schema(fields: dict[str, str]) -> str:
    """JSON Schema cho một object phẳng: mọi trường bắt buộc, không nhận trường lạ."""
    return json.dumps({
        "type": "object",
        "properties": {name: {"type": kind} for name, kind in fields.items()},
        "required": list(fields),
        "additionalProperties": False,
    })
```

Kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Chỉ dặn "trả về JSON".**

`misconception_prompt_only.py`:

```python
import json

# Một kiểu trả lời thường gặp khi chỉ dặn "hãy trả về JSON" (viết sẵn để minh họa)
answer = 'Dưới đây là JSON:\n```json\n{"category": "shipping"}\n```'
try:
    json.loads(answer)
except json.JSONDecodeError as problem:
    print("json.loads hỏng:", problem.msg, "ở vị trí", problem.pos)
```

```
json.loads hỏng: Expecting value ở vị trí 0
```

Sửa: dùng `output_config.format`, đừng cắt chuỗi bằng tay để đoán JSON nằm ở đâu.

**Tin rằng đúng schema là đúng.**

`misconception_schema_is_truth.py`:

```python
from schema import Ticket

# Đúng schema, nhưng tin nhắn không hề nêu mã đơn
message = "Đơn của mình trễ 5 ngày rồi!"
ticket = Ticket.model_validate_json('{"category": "shipping", "priority": 4, "order_id": "DH-0000"}')
print("Hợp lệ:", ticket.order_id)
print("Mã có trong tin nhắn:", ticket.order_id in message)
```

```
Hợp lệ: DH-0000
Mã có trong tin nhắn: False
```

Sửa: đối chiếu với nguồn, và cho phép `null`.

**Câu trả lời bị cắt.**

`broken_cut_off.py`:

```python
import sys

import anthropic

from extract import MESSAGE, MODEL
from fake_claude import FakeClaude, message, text
from schema import Ticket

sys.tracebacklimit = 0

cut = message(text('{"category": "shipp'), stop_reason="max_tokens")
with FakeClaude([cut]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    client.messages.parse(model=MODEL, max_tokens=8, output_format=Ticket,
                          messages=[{"role": "user", "content": MESSAGE}])
```

```
pydantic_core._pydantic_core.ValidationError: 1 validation error for Ticket
  Invalid JSON: EOF while parsing a string at line 1 column 19 [type=json_invalid, input_value='{"category": "shipp', input_type=str]
    For further information visit https://errors.pydantic.dev/2.14/v/json_invalid
```

Lỗi báo JSON hỏng chứ không nêu `max_tokens`. Muốn xử lý rõ ràng thì gọi `create` và xem `stop_reason` trước, hoặc bắt `ValidationError`. Sửa gốc: tăng `max_tokens`, chừa chỗ cho cả phần suy nghĩ.

# Tóm tắt

- Pydantic mô tả dữ liệu; `parse` gửi schema và trả đối tượng.
- Xem `stop_reason` trước khi đọc.
- Ràng buộc giá trị được kiểm ở phía bạn; lỗi thì sửa có giới hạn.
- Đúng schema chưa chắc đúng sự thật.

Bài tiếp theo: `018-choosing-a-model`, chọn mô hình theo chất lượng, giá và độ trễ.
