---
title: "Gọi API mô hình từ code"
track: llm/core
level: L1
prereqs:
  - tracks/python/core/L1-junior/025-http-requests
status: verified
scene3d: null
sources:
  - https://platform.claude.com/docs/en/build-with-claude/working-with-messages  # request, response, gửi lại toàn bộ lịch sử (đọc 2026-12-23)
  - https://platform.claude.com/docs/en/api/errors  # các khối thinking và lỗi 401 (đọc 2026-12-23)
  - https://platform.claude.com/docs/en/about-claude/pricing  # tính tiền theo token vào và ra (đọc 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Gửi một request tới Messages API bằng SDK `anthropic` và đọc đúng phần chữ trong response.
2. Giữ khóa API ngoài code, và không in khóa ra log.
3. Viết một lớp hội thoại gửi lại toàn bộ lịch sử ở mỗi lượt.
4. Giải thích `stop_reason` và `usage` trong response.

# Giải thích

Ở `python/core#025` bạn gọi API qua HTTP bằng `httpx`. Gọi mô hình cũng là HTTP: một request `POST` chứa câu hỏi, một response JSON chứa câu trả lời. Nhà cung cấp viết sẵn **SDK** (bộ thư viện) để bạn khỏi tự dựng header và đọc JSON. Bài này dùng SDK Python của Claude; các nhà cung cấp khác có cấu trúc gần giống.

## Bốn thứ trong một request

- `model`: tên mô hình, ví dụ `claude-opus-5-6`.
- `max_tokens`: trần số token mô hình được viết ra. Bắt buộc.
- `messages`: danh sách tin nhắn, mỗi cái có `role` (`user` hoặc `assistant`) và `content`.
- `system` (tùy chọn): chỉ dẫn áp cho cả cuộc trò chuyện.

**Token** là mẩu chữ mà mô hình đọc và viết (bài `002-how-llm-works`). Bạn trả tiền theo token vào và token ra.

## Response không phải một chuỗi

`response.content` là **danh sách khối**. Khối `text` chứa chữ; mô hình thật có thể trả thêm khối khác, ví dụ `thinking` (phần suy nghĩ trước khi đáp). Vì vậy hãy lọc theo `block.type`, đừng lấy khối số 0.

`stop_reason` cho biết vì sao mô hình dừng. `end_turn` là nói xong; `max_tokens` là bị cắt giữa chừng vì chạm trần.

## Mô hình không nhớ gì

API này **không lưu trạng thái**. Muốn mô hình "nhớ" câu trước, bạn gửi lại cả câu trước và câu trả lời cũ trong `messages`. Hội thoại càng dài, mỗi request càng nhiều token vào.

## Khóa API

**Khóa API** là mật khẩu tính tiền vào tài khoản của bạn. Quy tắc:

- Đặt trong biến môi trường `ANTHROPIC_API_KEY`; SDK tự đọc. Đăng nhập bằng `ant auth login` cũng được.
- Không viết khóa vào code, không commit file `.env`; thêm `.env` vào `.gitignore`.
- Không in khóa ra log. Lỡ lộ thì thu hồi ngay và tạo khóa mới.

## Bài này không gọi mô hình thật

`fake_claude.py` là một server nhỏ chạy trên máy bạn, nói cùng "giọng" HTTP với API thật nhưng **trả lời theo kịch bản viết sẵn**. SDK là SDK thật, chỉ khác địa chỉ `base_url`. Nhờ đó bạn chạy được mà không cần khóa, không tốn tiền, và xem được chính xác code đã gửi gì. Mọi câu trả lời trong các output dưới đây được viết sẵn trong file ví dụ, không phải do mô hình nghĩ ra; số token chỉ là ước lượng 4 ký tự một token.

Cài: `pip install -r requirements.txt`. Chạy với mô hình thật (tốn tiền): đặt `ANTHROPIC_API_KEY`, rồi tạo `anthropic.Anthropic()` không tham số.

# Ví dụ

## Ví dụ mẫu (I Do): một câu hỏi, một câu trả lời

`first_call.py`:

```python
import anthropic

from fake_claude import FakeClaude

with FakeClaude(["Token là mẩu chữ mà mô hình đọc và viết."]) as fake:
    # Gọi API thật: bỏ cả hai tham số, SDK tự đọc biến ANTHROPIC_API_KEY.
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    response = client.messages.create(
        model="claude-opus-5-6",
        max_tokens=300,
        system="Trả lời bằng tiếng Việt, tối đa hai câu.",
        messages=[{"role": "user", "content": "Token là gì?"}],
    )

for block in response.content:
    if block.type == "text":
        print(block.text)
print("stop_reason:", response.stop_reason)
print("input_tokens:", response.usage.input_tokens)
print("output_tokens:", response.usage.output_tokens)
```

```
Token là mẩu chữ mà mô hình đọc và viết.
stop_reason: end_turn
input_tokens: 24
output_tokens: 17
```

Vì sao viết như vậy:

- `FakeClaude([...])` nhận sẵn câu trả lời. Phần `with` tắt server khi xong.
- `max_tokens=300` đủ cho hai câu, và chặn câu trả lời dài bất thường.
- Vòng `for` lọc khối `text`, nên vẫn đúng khi response có thêm khối khác.
- `usage` là số để tính tiền; ghi lại nó từ ngày đầu.

## Giữ lịch sử

`conversation.py`:

```python
import anthropic

from fake_claude import FakeClaude


class Conversation:
    def __init__(self, client: anthropic.Anthropic, model: str = "claude-opus-5-6"):
        self.client = client
        self.model = model
        self.messages = []

    def ask(self, question: str) -> str:
        self.messages.append({"role": "user", "content": question})
        response = self.client.messages.create(
            model=self.model, max_tokens=300, messages=self.messages
        )
        # Lưu nguyên response.content, không chỉ phần chữ.
        self.messages.append({"role": "assistant", "content": response.content})
        return "".join(block.text for block in response.content if block.type == "text")


if __name__ == "__main__":
    with FakeClaude(["Chào An!", "Bạn tên là An."]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        chat = Conversation(client)
        print(chat.ask("Mình tên là An."))
        print(chat.ask("Mình tên gì?"))

    for number, request in enumerate(fake.requests, 1):
        print(f"Request {number} gửi {len(request['body']['messages'])} tin nhắn:")
        for sent in request["body"]["messages"]:
            print("  ", sent["role"])
```

```
Chào An!
Bạn tên là An.
Request 1 gửi 1 tin nhắn:
   user
Request 2 gửi 3 tin nhắn:
   user
   assistant
   user
```

Request thứ hai gửi 3 tin nhắn: câu cũ, câu trả lời cũ, câu mới. Câu trả lời cũ được lưu nguyên `response.content`, vì khi dùng công cụ hoặc thinking, API đòi các khối đó quay về đúng như đã nhận.

## Cùng làm (We Do): hoàn thiện `ask`

```python
def ask(self, question: str) -> str:
    self.messages.append({"role": "____", "content": question})
    response = self.client.messages.create(
        model=self.model, max_tokens=300, messages=self.____
    )
    self.messages.append({"role": "____", "content": response.____})
    return "".join(b.text for b in response.content if b.type == "text")
```

Gợi ý: hai vai luân phiên nhau, và câu trả lời phải vào lịch sử trước khi có câu hỏi kế tiếp.

Đáp án: `user`, `messages`, `assistant`, `content`.

## Tự làm (You Do)

1. `load_api_key(environ)`: trả khóa đã bỏ khoảng trắng; thiếu thì `raise RuntimeError` có tên biến cần đặt.
2. `mask_key(key)`: để in log, chỉ giữ 4 ký tự cuối; khóa từ 8 ký tự trở xuống thì che hết.
3. `reply_text(response)`: nối chữ của mọi khối `text`, bỏ khối khác.
4. `total_tokens(usages)`: trả `(tổng token vào, tổng token ra)` của nhiều lượt.

Lời giải:

`answers.py`:

```python
"""Lời giải phần Tự làm."""


def load_api_key(environ: dict) -> str:
    key = environ.get("ANTHROPIC_API_KEY", "").strip()
    if not key:
        raise RuntimeError("Chưa đặt biến môi trường ANTHROPIC_API_KEY")
    return key


def mask_key(key: str) -> str:
    """Chỉ để lại 4 ký tự cuối; khóa quá ngắn thì che hết."""
    if len(key) <= 8:
        return "****"
    return "****" + key[-4:]


def reply_text(response) -> str:
    return "".join(block.text for block in response.content if block.type == "text")


def total_tokens(usages: list) -> tuple[int, int]:
    return sum(u.input_tokens for u in usages), sum(u.output_tokens for u in usages)
```

Chúng được kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Chỉ gửi câu mới.**

`misconception_no_history.py`:

```python
import anthropic

from fake_claude import FakeClaude

with FakeClaude(["Chào An!", "Mình không biết tên bạn."]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    for question in ["Mình tên là An.", "Mình tên gì?"]:
        client.messages.create(
            model="claude-opus-5-6",
            max_tokens=300,
            messages=[{"role": "user", "content": question}],
        )

print(fake.requests[1]["body"]["messages"])
```

```
[{'role': 'user', 'content': 'Mình tên gì?'}]
```

Request thứ hai không có "Mình tên là An", nên mô hình thật không có cách nào biết tên. Sửa: giữ danh sách `messages` và thêm cả hai phía.

**Lấy `content[0]` làm câu trả lời.**

`misconception_first_block.py`:

```python
import anthropic

from fake_claude import FakeClaude, message, text

thinking = {"type": "thinking", "thinking": "", "signature": "sig-gia"}

with FakeClaude([message(thinking, text("Đáp án là C."))]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    response = client.messages.create(
        model="claude-opus-5-6",
        max_tokens=300,
        messages=[{"role": "user", "content": "Kiến tiếng Latin là gì? A, B hay C?"}],
    )

first = response.content[0]
print("Khối đầu tiên:", first.type)
print("Chữ lấy được:", repr(getattr(first, "text", "")))
```

```
Khối đầu tiên: thinking
Chữ lấy được: ''
```

Code không báo lỗi, chỉ ra chuỗi rỗng. Sửa: lọc theo `type`.

**Không có khóa.**

`broken_no_key.py`:

```python
import sys

import anthropic

sys.tracebacklimit = 0  # chỉ in dòng lỗi cho gọn

client = anthropic.Anthropic()  # không có ANTHROPIC_API_KEY, chưa đăng nhập
client.messages.create(
    model="claude-opus-5-6",
    max_tokens=300,
    messages=[{"role": "user", "content": "Chào"}],
)
```

```
TypeError: "Could not resolve authentication method. Expected one of api_key, auth_token, or credentials to be set. Or for the `Authorization` header to be explicitly omitted"
```

Đặt `ANTHROPIC_API_KEY` hoặc đăng nhập bằng `ant auth login`. Đừng "sửa" bằng cách dán khóa vào code.

**Quên `max_tokens`.**

`broken_no_max_tokens.py`:

```python
import sys

import anthropic

sys.tracebacklimit = 0

client = anthropic.Anthropic(api_key="fake-key")
client.messages.create(model="claude-opus-5-6", messages=[{"role": "user", "content": "Chào"}])
```

```
TypeError: Missing required arguments; Expected either ('max_tokens', 'messages' and 'model') or ('max_tokens', 'messages', 'model' and 'stream') arguments to be given
```

SDK chặn lỗi này trước khi gửi request.

# Tóm tắt

- Một request cần `model`, `max_tokens`, `messages`.
- `response.content` là danh sách khối; lọc khối `text`, và xem `stop_reason`.
- API không nhớ: mỗi lượt gửi lại toàn bộ lịch sử.
- Khóa API nằm trong biến môi trường, không nằm trong code hay log.

Bài tiếp theo: `014-streaming-and-errors`, nhận câu trả lời dần dần và xử lý khi API lỗi.
