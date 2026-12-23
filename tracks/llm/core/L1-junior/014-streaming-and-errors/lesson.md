---
title: "Stream và xử lý lỗi"
track: llm/core
level: L1
prereqs:
  - tracks/llm/core/L1-junior/013-call-model-api
status: verified
scene3d: null
sources:
  - https://platform.claude.com/docs/en/build-with-claude/streaming
  - https://platform.claude.com/docs/en/api/errors
  - https://platform.claude.com/docs/en/api/handle-errors  # bắt lỗi theo loại, lỗi giữa stream (đọc 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Nhận câu trả lời theo từng mẩu bằng `messages.stream`, và lấy lại message hoàn chỉnh.
2. Giải thích lỗi nào SDK tự thử lại, lỗi nào không, và đặt giới hạn bằng `max_retries`, `timeout`.
3. Viết chuỗi `except` từ hẹp tới rộng mà không nuốt lỗi của chính mình.
4. Xử lý lỗi xảy ra giữa một stream.

# Giải thích

Ở `013-call-model-api` bạn gọi `create` và đợi trọn câu. Câu dài thì người dùng nhìn màn hình trống. Và API là dịch vụ qua mạng: sẽ có lúc bận, chậm hoặc từ chối.

## Stream

**Stream** nghĩa là server gửi câu trả lời thành nhiều sự kiện nhỏ trên cùng một kết nối (chuẩn **SSE**, server-sent events). Bạn dùng `client.messages.stream(...)` trong khối `with`:

- `stream.text_stream` cho từng mẩu chữ;
- `stream.get_final_message()` cho message đầy đủ, có `usage` và `stop_reason`.

Stream không làm mô hình viết nhanh hơn, chỉ cho người dùng thấy sớm hơn. Câu trả lời rất dài cũng nên stream để khỏi đụng giới hạn thời gian của kết nối.

## Lỗi trước khi có câu trả lời

| Mã | Ý nghĩa | Thử lại? |
|---|---|---|
| 400 | request sai | không, sửa code |
| 401, 403 | khóa sai, không có quyền | không |
| 429 | quá giới hạn tốc độ hoặc chi tiêu | có, sau thời gian `retry-after` |
| 500, 529 | API lỗi hoặc quá tải | có |

SDK đã tự thử lại lỗi kết nối, timeout, 408, 409, 429 và 5xx, mặc định tối đa 2 lần, chờ lâu dần hoặc theo header `retry-after`. Vì vậy **đừng bọc thêm vòng thử lại của riêng bạn** nếu chưa tính: 3 lần của bạn nhân 3 lần của SDK là 9 request. Muốn đổi thì đặt `max_retries` và `timeout` khi tạo client.

## Lỗi giữa stream

Khi stream đã bắt đầu, server đã trả mã 200. Lỗi về sau tới dưới dạng một sự kiện `error`; SDK ném `APIStatusError` và **không tự thử lại**. Phải kiểm tra `error.type`, không kiểm tra mã HTTP.

Đứt kết nối giữa stream thì khác nữa: không có sự kiện nào, và lỗi là `httpx2.TransportError` từ thư viện HTTP bên dưới.

Các output dưới đây do server giả trong `fake_claude.py` tạo theo kịch bản (xem bài 013). Nó mô phỏng mã lỗi và stream, còn tốc độ thật và giới hạn thật thì không. Cài: `pip install -r requirements.txt`.

# Ví dụ

## Ví dụ mẫu (I Do): stream

`client.py` giữ phần dùng chung:

```python
import anthropic

from fake_claude import FakeClaude

ASK = {"model": "claude-opus-5-6", "max_tokens": 300,
       "messages": [{"role": "user", "content": "Vì sao trời xanh?"}]}


def client_for(fake: FakeClaude, **options) -> anthropic.Anthropic:
    return anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key", **options)
```

`stream_demo.py`:

```python
from client import ASK, client_for
from fake_claude import FakeClaude

with FakeClaude(["Ánh sáng xanh bị không khí tán xạ nhiều hơn."]) as fake:
    with client_for(fake).messages.stream(**ASK) as stream:
        for number, chunk in enumerate(stream.text_stream, 1):
            print(f"mẩu {number}: {chunk!r}")
        final = stream.get_final_message()

print("stop_reason:", final.stop_reason)
print("output_tokens:", final.usage.output_tokens)
print("stream trong request:", fake.requests[0]["body"]["stream"])
```

```
mẩu 1: 'Ánh sáng'
mẩu 2: ' xanh bị'
mẩu 3: ' không k'
mẩu 4: 'hí tán x'
mẩu 5: 'ạ nhiều '
mẩu 6: 'hơn.'
stop_reason: end_turn
output_tokens: 18
stream trong request: True
```

Vòng `for` chạy ngay khi mẩu đầu tới. `get_final_message` gọi sau vòng lặp, vẫn trong `with`, để lấy `stop_reason` và số token. Độ dài mỗi mẩu do server quyết định; code không được giả định một mẩu là một từ.

## Thử lại có giới hạn

`retry_demo.py`:

```python
import anthropic

from client import ASK, client_for
from fake_claude import FakeClaude, error

busy = error(429, "Rate limit reached", retry_after=1)

with FakeClaude([busy, error(529, "Overloaded"), "Được rồi."]) as fake:
    response = client_for(fake).messages.create(**ASK)  # mặc định thử lại tối đa 2 lần
    reply = "".join(block.text for block in response.content if block.type == "text")
    print(reply, "sau", len(fake.requests), "lần gửi")

with FakeClaude([busy] * 3) as fake:
    try:
        client_for(fake, max_retries=1).messages.create(**ASK)
    except anthropic.RateLimitError as problem:
        print("Bỏ cuộc sau", len(fake.requests), "lần gửi:", problem.status_code, problem.type)

with FakeClaude([error(400, "max_tokens: too large")]) as fake:
    try:
        client_for(fake).messages.create(**ASK)
    except anthropic.BadRequestError as problem:
        print("400 không thử lại,", len(fake.requests), "lần gửi, request_id:", problem.request_id)
```

```
Được rồi. sau 3 lần gửi
Bỏ cuộc sau 2 lần gửi: 429 rate_limit_error
400 không thử lại, 1 lần gửi, request_id: req_fake_1
```

Ca đầu: hai lỗi tạm thời rồi thành công, code của bạn không thấy gì. Ca hai: `max_retries=1` nghĩa là tổng cộng 2 lần gửi. Ca ba: 400 gửi đúng một lần. `request_id` là thứ cần gửi kèm khi hỏi hỗ trợ.

## Bắt lỗi từ hẹp tới rộng

`handle.py`:

```python
import anthropic

from client import ASK, client_for
from fake_claude import FakeClaude, error, message, text


def ask(client: anthropic.Anthropic) -> str:
    try:
        response = client.messages.create(**ASK)
    except anthropic.RateLimitError:
        return "Đang quá giới hạn tốc độ, thử lại sau."
    except anthropic.APITimeoutError:
        return "Chờ quá lâu."
    except anthropic.APIConnectionError:
        return "Không nối được tới API."
    except anthropic.APIStatusError as problem:
        if problem.status_code >= 500:
            return "API đang lỗi, thử lại sau."
        raise  # 400, 401, 403...: lỗi của mình, đừng nuốt
    return "".join(block.text for block in response.content if block.type == "text")


if __name__ == "__main__":
    slow = message(text("chậm"), delay=1)
    for reply in [error(429), slow, error(529)]:
        with FakeClaude([reply]) as fake:
            print(ask(client_for(fake, max_retries=0, timeout=0.3)))
    print(ask(anthropic.Anthropic(base_url="http://127.0.0.1:1", api_key="fake-key", max_retries=0)))
```

```
Đang quá giới hạn tốc độ, thử lại sau.
Chờ quá lâu.
API đang lỗi, thử lại sau.
Không nối được tới API.
```

Thứ tự có ý nghĩa: `APITimeoutError` là con của `APIConnectionError`, và `RateLimitError` là con của `APIStatusError`. Đặt lớp cha trước thì nhánh con không bao giờ chạy. Nhánh cuối `raise` lại các lỗi 4xx: che chúng đi thì không ai biết code sai.

## Cùng làm (We Do): thử lại một stream

```python
for attempt in range(1, attempts + 1):
    chunks = []
    try:
        stream_text(client, chunks.append, **request)
    except anthropic.____ as problem:
        if problem.type != "____" or attempt == ____:
            raise
    else:
        return "".join(chunks)
```

Gợi ý: `chunks` được tạo lại ở mỗi vòng. Nghĩ xem vì sao.

Đáp án: `APIStatusError`, `overloaded_error`, `attempts`. Phần dở của lần hỏng bị bỏ đi.

## Tự làm (You Do)

1. `is_retryable(status)`: trả `True` đúng với các mã SDK thử lại.
2. `stream_text(client, on_chunk, **request)`: gọi `on_chunk` cho mỗi mẩu, trả toàn bộ chữ.
3. `stream_with_retry(client, attempts, **request)`: thử lại khi stream lỗi `overloaded_error`, tối đa `attempts` lần, không để lại phần dở.

Lời giải:

`answers.py`:

```python
"""Lời giải phần Tự làm."""
import anthropic


def is_retryable(status: int) -> bool:
    return status in (408, 409, 429) or status >= 500


def stream_text(client: anthropic.Anthropic, on_chunk, **request) -> str:
    with client.messages.stream(**request) as stream:
        for chunk in stream.text_stream:
            on_chunk(chunk)
        return stream.get_final_text()


def stream_with_retry(client: anthropic.Anthropic, attempts: int = 3, **request) -> str:
    """Lỗi giữa stream thì bỏ phần dở và gửi lại từ đầu; SDK không tự làm việc này."""
    for attempt in range(1, attempts + 1):
        chunks = []
        try:
            stream_text(client, chunks.append, **request)
        except anthropic.APIStatusError as problem:
            if problem.type != "overloaded_error" or attempt == attempts:
                raise
        else:
            return "".join(chunks)
    raise ValueError("attempts phải lớn hơn 0")
```

Chúng được kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Thử lại lỗi 400.**

`misconception_retry_400.py`:

```python
import anthropic

from client import ASK, client_for
from fake_claude import FakeClaude, error

with FakeClaude([error(400, "max_tokens: too large")] * 3) as fake:
    client = client_for(fake)
    for attempt in range(3):
        try:
            client.messages.create(**ASK)
        except anthropic.APIError as problem:
            print(f"lần {attempt + 1}: {problem.status_code}")

print("Số request đã gửi:", len(fake.requests))
```

```
lần 1: 400
lần 2: 400
lần 3: 400
Số request đã gửi: 3
```

Ba request giống hệt nhau thì hỏng giống hệt nhau. Sửa: chỉ thử lại lỗi tạm thời, và để SDK làm.

**Nuốt mọi lỗi.**

`misconception_silent.py`:

```python
from client import ASK, client_for
from fake_claude import FakeClaude, error


def ask(client):
    try:
        return client.messages.create(**ASK).content[0].text
    except Exception:
        return ""


with FakeClaude([error(401, "invalid x-api-key")]) as fake:
    print("Câu trả lời:", repr(ask(client_for(fake))))
```

```
Câu trả lời: ''
```

Khóa sai mà người dùng chỉ thấy câu trả lời rỗng. Sửa: bắt đúng loại lỗi bạn xử lý được.

**Thử lại mà giữ phần đã in.**

`misconception_partial.py`:

```python
import anthropic

from client import ASK, client_for
from fake_claude import FakeClaude, message, text

replies = [message(text("Vì ánh sáng"), break_stream=True), "Vì ánh sáng xanh tán xạ."]

with FakeClaude(replies) as fake:
    screen = ""
    for attempt in range(2):
        try:
            with client_for(fake).messages.stream(**ASK) as stream:
                for chunk in stream.text_stream:
                    screen += chunk  # in thẳng ra màn hình
            break
        except anthropic.APIStatusError:
            pass

print(screen)
```

```
Vì ánh sángVì ánh sáng xanh tán xạ.
```

Màn hình có hai câu dính nhau. Sửa: xóa phần dở trước khi gửi lại, hoặc chỉ hiển thị sau khi xong.

**Không bắt lỗi quá tải.**

`broken_overloaded.py`:

```python
import sys

from client import ASK, client_for
from fake_claude import FakeClaude, error

sys.tracebacklimit = 0

with FakeClaude([error(529, "Overloaded")]) as fake:
    client_for(fake, max_retries=0).messages.create(**ASK)
```

```
anthropic.OverloadedError: 529 Overloaded (request_id: req_fake_1, path: /v1/messages, type: overloaded_error)
```

Lớp lỗi cho 529 là `OverloadedError`, con của `InternalServerError` và `APIStatusError`.

# Tóm tắt

- `messages.stream` cho chữ sớm; `get_final_message` cho message đầy đủ.
- SDK tự thử lại lỗi tạm thời, tối đa 2 lần; chỉnh bằng `max_retries`, `timeout`.
- `except` từ hẹp tới rộng; lỗi của mình thì `raise`.
- Lỗi giữa stream không được thử lại tự động; nhớ bỏ phần dở.

Bài tiếp theo: `015-tokens-and-cost`, đếm token và tính tiền.
