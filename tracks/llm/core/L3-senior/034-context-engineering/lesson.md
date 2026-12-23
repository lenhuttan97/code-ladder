---
title: "Context engineering: chọn, nén, tách và lưu"
track: llm/core
level: L3
prereqs:
  - tracks/llm/core/L2-mid/029-agent-loop
status: verified
scene3d: null
sources:
  - https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents  # context rot, lấy đúng lúc, compaction, ghi chú, agent con (đọc 2026-12-23)
  - https://platform.claude.com/docs/en/build-with-claude/context-editing  # xóa kết quả công cụ phía server, beta (đọc 2026-12-23)
  - https://platform.claude.com/docs/en/build-with-claude/context-windows  # mọi thứ trong request đều chiếm cửa sổ (đọc 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích vì sao context dài vừa tốn tiền vừa giảm chất lượng.
2. Áp dụng bốn cách: chọn, nén, tách, lưu ra ngoài, và nói cái giá của từng cách.
3. Xóa kết quả công cụ cũ mà vẫn giữ lịch sử hợp lệ.
4. Viết bộ nhớ ngoài an toàn với tên file do mô hình chọn.

# Giải thích

Bài `029-agent-loop` cho agent chạy nhiều bước: mỗi bước thêm một lời gọi công cụ và kết quả của nó vào `messages`. Sau vài chục bước, phần lớn context là dữ liệu cũ. Bài `015-tokens-and-cost` cắt lịch sử chat; agent cần cách tinh hơn.

**Context engineering** là việc chọn đưa gì vào context ở **mỗi** lượt gọi. Context có hạn, và càng dài thì mô hình càng khó nhớ đúng từng chi tiết (hiện tượng thường gọi là **context rot**). Mục tiêu là ít token nhất mà vẫn đủ để làm đúng.

## Bốn cách

| Cách | Làm gì | Cái giá |
|---|---|---|
| **Chọn** | Chỉ đưa mục lục hay đường dẫn; agent đọc khi cần | Thêm bước, có thể đọc thiếu |
| **Nén** | Xóa kết quả cũ, hoặc tóm tắt lịch sử (**compaction**) | Mất chi tiết |
| **Tách** | Giao việc cho agent con có context riêng, nhận về tóm tắt | Thêm request, thêm tiền |
| **Lưu** | Ghi chú ra file, đọc lại khi cần | Agent phải biết ghi đúng điều |

Nên thử cách nhẹ trước: xóa kết quả công cụ cũ mất ít hơn tóm tắt cả cuộc trò chuyện.

## Một luật của Messages API

Mỗi `tool_result` phải đi sau đúng khối `tool_use` cùng `id`. Khi cắt lịch sử, giữ hoặc bỏ **cả cặp**; hoặc giữ cặp và chỉ rút ngắn nội dung kết quả.

## Làm ở server

Claude API có **context editing** (beta, header `context-management-2025-06-27`): bạn gửi nguyên lịch sử, server xóa kết quả cũ trước khi mô hình đọc. API còn có compaction phía server, là lựa chọn tài liệu khuyên dùng trước cho hội thoại dài. Tự sửa lịch sử ở client trên các mô hình mới có thể làm hỏng các khối `thinking` cũ; làm ở server thì không.

## Số trong bài từ đâu

Lịch sử trong `history.py` viết sẵn; các câu trả lời đến từ server giả `fake_claude.py`; số token là ước lượng 4 ký tự một token. Server giả **không** xóa gì theo `context_management` và không đánh giá chất lượng tóm tắt. Cài: `pip install -r requirements.txt`.

# Ví dụ

## Ví dụ mẫu (I Do): một lịch sử, bốn cách

`context.py`:

```python
import json

CLEARED = "[đã xóa kết quả cũ, đọc lại bằng công cụ nếu cần]"


def estimate_tokens(messages: list) -> int:
    """Ước lượng 4 ký tự = 1 token; dùng thật thì gọi client.messages.count_tokens."""
    return len(json.dumps(messages, ensure_ascii=False)) // 4


def clear_tool_results(messages: list, keep: int = 1) -> list:
    """Giữ `keep` kết quả công cụ mới nhất, thay các kết quả cũ hơn bằng một dòng ngắn."""
    results = [block for m in messages if isinstance(m["content"], list)
               for block in m["content"] if block.get("type") == "tool_result"]
    old = {block["tool_use_id"] for block in results[: max(len(results) - keep, 0)]}

    def shorten(block):
        if block.get("type") == "tool_result" and block["tool_use_id"] in old:
            return {**block, "content": CLEARED}
        return block

    return [{**m, "content": [shorten(b) for b in m["content"]]} if isinstance(m["content"], list) else m
            for m in messages]


def compact(client, model: str, messages: list) -> list:
    """Thay cả lịch sử bằng một bản tóm tắt do mô hình viết."""
    transcript = json.dumps(messages, ensure_ascii=False)
    response = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=[{"role": "user", "content":
                   "Tóm tắt để tiếp tục công việc: mục tiêu, việc đã làm, điều đã tìm được, "
                   f"việc còn lại.\n<transcript>{transcript}</transcript>"}],
    )
    summary = "".join(b.text for b in response.content if b.type == "text")
    return [{"role": "user", "content": f"<summary>{summary}</summary>"}]
```

`history.py` dựng lịch sử của một agent đã đọc ba tài liệu `docs/refund.md`, `docs/shipping.md`, `docs/warranty.md`. `compare.py`:

```python
import anthropic

from context import clear_tool_results, compact, estimate_tokens
from fake_claude import FakeClaude
from history import FILES, build_history

history = build_history()
summary = "Đã đọc 3 tài liệu. Hoàn tiền 5 ngày; giao 2 đến 5 ngày; đồ điện bảo hành 12 tháng."

with FakeClaude([summary]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    compacted = compact(client, "claude-haiku-5-5", history)

index = [{"role": "user", "content": f"Tài liệu có sẵn: {', '.join(FILES)}"}]
for name, messages in [("giữ nguyên", history),
                       ("xóa kết quả cũ, giữ 1", clear_tool_results(history)),
                       ("tóm tắt (compaction)", compacted),
                       ("chỉ đưa mục lục", index)]:
    print(f"{name:24} {estimate_tokens(messages):5} token ước lượng")
```

```
giữ nguyên                1868 token ước lượng
xóa kết quả cũ, giữ 1      766 token ước lượng
tóm tắt (compaction)        33 token ước lượng
chỉ đưa mục lục             21 token ước lượng
```

- Kết quả công cụ chiếm gần hết: xóa hai cái cũ đã bớt hơn nửa.
- Tóm tắt còn ít hơn nữa, nhưng chỉ đúng bằng những gì bản tóm tắt giữ lại.
- Mục lục rẻ nhất, đổi lại agent phải đọc lại khi cần.

## Xóa ở server

`server_side.py`:

```python
import json

import anthropic

from fake_claude import FakeClaude
from history import build_history

with FakeClaude(["Xong."]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    client.beta.messages.create(
        model="claude-sonnet-5-6",
        max_tokens=500,
        messages=build_history(),
        tools=[{"name": "read_doc", "description": "Đọc một tài liệu chính sách",
                "input_schema": {"type": "object", "properties": {"name": {"type": "string"}},
                                 "required": ["name"]}}],
        betas=["context-management-2025-06-27"],
        context_management={"edits": [{"type": "clear_tool_uses_20250919",
                                       "trigger": {"type": "input_tokens", "value": 30000},
                                       "keep": {"type": "tool_uses", "value": 3}}]},
    )

request = fake.requests[0]
print("anthropic-beta:", request["headers"]["anthropic-beta"])
print(json.dumps(request["body"]["context_management"], ensure_ascii=False))
```

```
anthropic-beta: context-management-2025-06-27
{"edits": [{"type": "clear_tool_uses_20250919", "trigger": {"type": "input_tokens", "value": 30000}, "keep": {"type": "tool_uses", "value": 3}}]}
```

`trigger` 30.000 token nghĩa là lịch sử nhỏ trong ví dụ sẽ chưa bị xóa gì ngay cả với API thật. `keep` giữ 3 cặp mới nhất.

## Tách: agent con

`subagent.py`:

```python
import anthropic

from fake_claude import FakeClaude
from history import FILES, read_doc


def research(client: anthropic.Anthropic, name: str) -> str:
    """Agent con: context riêng chỉ có một tài liệu, trả về đúng phần tóm tắt."""
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=200,
        messages=[{"role": "user", "content": f"Nêu một ý chính:\n<doc>{read_doc(name)}</doc>"}],
    )
    return "".join(b.text for b in response.content if b.type == "text")


if __name__ == "__main__":
    facts = ["Hoàn tiền trong 5 ngày làm việc.", "Giao 2 đến 5 ngày.", "Đồ điện bảo hành 12 tháng."]
    with FakeClaude(facts + ["Khách được hoàn tiền trong 5 ngày và bảo hành 12 tháng."]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        notes = [research(client, name) for name in FILES]
        client.messages.create(model="claude-sonnet-5-6", max_tokens=300, messages=[
            {"role": "user", "content": "Viết câu trả lời từ các ghi chú:\n" + "\n".join(notes)}])

    for number, request in enumerate(fake.requests, 1):
        print(f"request {number} ({request['body']['model']}): {len(str(request['body']['messages']))} ký tự")
```

```
request 1 (claude-haiku-5-5): 2316 ký tự
request 2 (claude-haiku-5-5): 2315 ký tự
request 3 (claude-haiku-5-5): 2280 ký tự
request 4 (claude-sonnet-5-6): 147 ký tự
```

Ba request đầu mang một tài liệu mỗi cái; request cuối chỉ mang ba dòng ghi chú. Tổng token gửi đi **không giảm**, lại thêm ba lượt gọi. Cái được là context của agent chính gọn, và mỗi agent con chỉ thấy việc của nó.

## Lưu: ghi chú ngoài

`notes.py`:

```python
from pathlib import Path


class Notes:
    """Bộ nhớ ngoài: ghi chú nằm trên đĩa, không chiếm context cho tới khi đọc."""

    def __init__(self, folder: Path):
        self.folder = folder.resolve()

    def _path(self, name: str) -> Path:
        path = (self.folder / name).resolve()
        if path.parent != self.folder:  # tên do mô hình chọn, không tin được
            raise ValueError(f"tên ghi chú không hợp lệ: {name}")
        return path

    def write(self, name: str, text: str) -> None:
        self._path(name).write_text(text, encoding="utf-8")

    def read(self, name: str) -> str:
        path = self._path(name)
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def names(self) -> list[str]:
        return sorted(p.name for p in self.folder.iterdir())
```

Tên ghi chú do mô hình chọn, nên coi như đầu vào không tin được: `_path` chỉ nhận tên nằm ngay trong thư mục.

## Cùng làm (We Do): xóa mà vẫn giữ cặp

```python
def shorten(block):
    if block.get("type") == "____" and block["____"] in old:
        return {**block, "____": CLEARED}
    return block
```

Gợi ý: chỉ nội dung thay đổi, `id` giữ nguyên.

Đáp án: `tool_result`, `tool_use_id`, `content`.

## Tự làm (You Do)

1. `select_docs(question, index)`: tên tài liệu có từ khóa nằm trong câu hỏi.
2. `needs_compaction(tokens, window, ratio=0.8)`: đã tới ngưỡng chưa.
3. `keep_recent(messages, summary, turns)`: tóm tắt ở đầu, giữ nguyên `turns` cặp cuối, vai vẫn luân phiên.
4. `append_note(path, line)`: thêm một dòng vào file ghi chú.

Lời giải:

`answers.py`:

```python
"""Lời giải phần Tự làm."""
from pathlib import Path


def select_docs(question: str, index: dict[str, str]) -> list[str]:
    """Chỉ lấy tài liệu có từ khóa xuất hiện trong câu hỏi."""
    text = question.lower()
    return [name for name, keyword in index.items() if keyword.lower() in text]


def needs_compaction(tokens: int, window: int, ratio: float = 0.8) -> bool:
    return tokens >= window * ratio


def keep_recent(messages: list, summary: str, turns: int) -> list:
    """Tóm tắt phần cũ, giữ nguyên `turns` cặp cuối (messages luân phiên user/assistant)."""
    recent = messages[-2 * turns:] if turns else []
    head = {"role": "user", "content": f"<summary>{summary}</summary>"}
    if recent and recent[0]["role"] == "user":
        head = {"role": "user", "content": head["content"] + "\n" + recent[0]["content"]}
        recent = recent[1:]
    return [head] + recent


def append_note(path: Path, line: str) -> None:
    with path.open("a", encoding="utf-8") as file:
        file.write(line.rstrip("\n") + "\n")
```

Kiểm tra trong `test_answers.py`. Bài 3 áp dụng cho chat chữ; lịch sử có công cụ thì phải cắt ở ranh giới cặp.

# Lỗi hay gặp

**Cắt rời một cặp.**

`misconception_drop_pair.py`:

```python
from history import build_history

history = build_history()
trimmed = history[:1] + history[2:]  # bỏ tin assistant chứa tool_use đầu tiên cho gọn

asked = {b["id"] for m in trimmed if m["role"] == "assistant" for b in m["content"] if b["type"] == "tool_use"}
answered = {b["tool_use_id"] for m in trimmed[1:] if m["role"] == "user"
            for b in m["content"] if b["type"] == "tool_result"}
print("tool_result không còn tool_use:", sorted(answered - asked))
```

```
tool_result không còn tool_use: ['toolu_1']
```

API thật từ chối lịch sử như vậy. Sửa: cắt cả cặp, hoặc chỉ rút nội dung.

**Tin rằng tóm tắt giữ đủ.**

`misconception_lossy.py`:

```python
from history import build_history, read_doc

summary = "Đã đọc chính sách hoàn tiền, giao hàng và bảo hành."
question = "Đồ rơi vỡ có được bảo hành không?"

print("Bản gốc có câu trả lời:", "không bảo hành rơi vỡ" in str(build_history()))
print("Bản tóm tắt có câu trả lời:", "rơi vỡ" in summary)
```

```
Bản gốc có câu trả lời: True
Bản tóm tắt có câu trả lời: False
```

Sửa: nói rõ trong prompt tóm tắt điều gì phải giữ, lưu điều quan trọng ra ghi chú, và có ca kiểm tra hỏi lại chi tiết sau khi nén.

**Ghi file theo tên mô hình đưa.**

`broken_note_name.py`:

```python
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from notes import Notes

sys.tracebacklimit = 0

with TemporaryDirectory() as folder:
    Notes(Path(folder)).write("../../etc/passwd", "x")
```

```
ValueError: tên ghi chú không hợp lệ: ../../etc/passwd
```

Lỗi này là cố ý: không có kiểm tra, mô hình (hoặc kẻ chèn lệnh vào tài liệu) ghi được ra ngoài thư mục. Bài `037-llm-security` nói tiếp.

# Tóm tắt

- Context là ngân sách: ít token nhất mà vẫn đủ.
- Chọn, nén, tách, lưu; mỗi cách có cái giá.
- Giữ cặp `tool_use` và `tool_result`.
- Đo lại chất lượng sau khi nén, đừng chỉ đo token.

Bài tiếp theo: `035-agent-patterns`, chọn mẫu agent đơn giản nhất đủ dùng.
