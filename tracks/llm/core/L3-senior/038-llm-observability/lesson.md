---
title: "Giám sát: trace, chất lượng, chi phí, độ trễ"
track: llm/core
level: L3
prereqs:
  - tracks/llm/core/L2-mid/033-mini-project-agent
status: verified
scene3d: null
sources:
  - https://opentelemetry.io/docs/specs/semconv/gen-ai/
  - https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/client-inference.md  # quy ước GenAI, trạng thái Development (đọc 2026-12-23)
  - https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/registry/spans/gen_ai.client.inference.md  # tên thuộc tính của span gọi mô hình (đọc 2026-12-23)
  - https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/execute-tool.md  # span công cụ (đọc 2026-12-23)
  - https://platform.claude.com/docs/en/about-claude/pricing  # giá vào, ra, đọc cache (đọc 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Ghi trace gồm span cha con cho một lượt agent.
2. Đặt tên thuộc tính theo quy ước GenAI của OpenTelemetry.
3. Che dữ liệu cá nhân và mặc định không ghi nội dung.
4. Tính tỉ lệ lỗi, p50, p95, chi phí và tỉ lệ bị chê, so hai phiên bản prompt.

# Giải thích

Bài `036-agent-evals` chấm agent **trước** khi phát hành. Khi đã chạy thật, câu hỏi là: nó đang làm gì, tốn bao nhiêu, chậm ở đâu, có tệ đi không.

## Trace và span

Một **trace** là cả một yêu cầu. Nó gồm nhiều **span**, mỗi span là một bước có thời gian và thuộc tính. Span con trỏ tới span cha, nên thấy được lượt gọi mô hình và công cụ nằm trong lượt agent nào.

## Đặt tên chung

OpenTelemetry có quy ước GenAI: `gen_ai.operation.name` (`chat`, `execute_tool`, `invoke_agent`), `gen_ai.request.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`... Quy ước ghi rõ `input_tokens` **gồm cả** token đọc và ghi cache. API của Anthropic trả ba số riêng, nên code phải cộng lại. Quy ước đang ở trạng thái **Development**, tên còn có thể đổi.

Bài này tự viết bộ ghi nhỏ để thấy cấu trúc. Hệ thống thật thường dùng SDK OpenTelemetry và gửi sang công cụ xem trace; phần đó bài này không chạy.

## Bốn nhóm số

| Nhóm | Ví dụ | Lưu ý |
|---|---|---|
| Lỗi | tỉ lệ lượt lỗi, loại lỗi | đếm theo `error.type` |
| Độ trễ | p50, p95 | trung bình che mất đuôi chậm |
| Chi phí | token nhân giá | giá khác nhau theo mô hình và cache |
| Chất lượng | tỉ lệ bị chê | chỉ tính trên lượt **có** phản hồi |

## Riêng tư

Câu hỏi của khách thường chứa email, số điện thoại, địa chỉ. Mặc định **không ghi nội dung**. Cần ghi để gỡ lỗi thì che trước, giới hạn người xem và thời gian giữ. Che bằng biểu thức chính quy chỉ bắt được thứ có hình dạng cố định.

## Số trong bài từ đâu

- `trace_demo.py` dùng `anthropic` SDK thật trỏ vào **server giả** `fake_claude.py`; câu trả lời và số token là viết sẵn, đồng hồ cũng giả.
- `traffic.jsonl` là **dữ liệu tổng hợp** 200 lượt, sinh bằng số ngẫu nhiên có hạt giống. Nó không đo mô hình nào.
- Giá lấy từ trang giá ngày 2026-12-23.

# Ví dụ

## Ví dụ mẫu (I Do): trace một lượt agent

`telemetry.py`:

```python
"""Trace tối giản, đặt tên theo quy ước GenAI của OpenTelemetry (trạng thái: Development)."""
import itertools
import re
import time
from contextlib import contextmanager

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
PHONE = re.compile(r"(?<!\w)(?:\+84|0)(?:[ .-]?\d){9}(?!\w)")


def redact(text: str) -> str:
    """Che email và số điện thoại Việt Nam. Không bắt được tên hay địa chỉ."""
    return PHONE.sub("[phone]", EMAIL.sub("[email]", text))


class Tracer:
    def __init__(self, clock=time.monotonic):
        self.clock, self.spans, self._stack = clock, [], []
        self._ids = itertools.count(1)

    @contextmanager
    def span(self, name: str, **attributes):
        span = {"id": next(self._ids), "parent": self._stack[-1]["id"] if self._stack else None,
                "name": name, "attributes": dict(attributes)}
        self.spans.append(span)
        self._stack.append(span)
        start = self.clock()
        try:
            yield span["attributes"]
        except Exception as problem:
            span["attributes"]["error.type"] = type(problem).__name__  # không ghi nội dung lỗi
            raise
        finally:
            span["duration"] = self.clock() - start
            self._stack.pop()


def traced_chat(tracer: Tracer, client, *, record_content: bool = False, **request):
    with tracer.span(f"chat {request['model']}", **{
            "gen_ai.operation.name": "chat", "gen_ai.provider.name": "anthropic",
            "gen_ai.request.model": request["model"], "gen_ai.request.max_tokens": request["max_tokens"],
    }) as attributes:
        response = client.messages.create(**request)
        usage = response.usage
        read, write = usage.cache_read_input_tokens or 0, usage.cache_creation_input_tokens or 0
        attributes.update({
            "gen_ai.response.id": response.id,
            "gen_ai.response.model": response.model,
            "gen_ai.response.finish_reasons": [response.stop_reason],
            # quy ước: tổng token vào gồm cả phần đọc và ghi cache
            "gen_ai.usage.input_tokens": usage.input_tokens + read + write,
            "gen_ai.usage.cache_read.input_tokens": read,
            "gen_ai.usage.cache_write.input_tokens": write,
            "gen_ai.usage.output_tokens": usage.output_tokens,
        })
        if record_content:  # mặc định TẮT; bật thì vẫn phải che
            attributes["app.last_message"] = redact(str(request["messages"][-1]["content"]))
        return response
```

`trace_demo.py`:

```python
import itertools

import anthropic

from fake_claude import FakeClaude, message, text, tool_use
from telemetry import Tracer, traced_chat

ticks = itertools.count()
tracer = Tracer(clock=lambda: next(ticks) * 0.25)  # đồng hồ giả để output không đổi
question = "Đơn DH-7 của codeladder@example.com, gọi 0912 345 678 giúp mình"

replies = [message(tool_use("get_order", {"id": "DH-7"}), usage={"input_tokens": 420, "output_tokens": 40}),
           message(text("Đơn đang giao."), usage={"input_tokens": 80, "output_tokens": 12,
                                                  "cache_read_input_tokens": 400})]
with FakeClaude(replies) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    messages = [{"role": "user", "content": question}]
    with tracer.span("invoke_agent support", **{"gen_ai.operation.name": "invoke_agent"}):
        first = traced_chat(tracer, client, record_content=True, model="claude-haiku-5-5",
                            max_tokens=300, messages=messages)
        call = first.content[0]
        with tracer.span(f"execute_tool {call.name}", **{"gen_ai.operation.name": "execute_tool",
                                                        "gen_ai.tool.name": call.name}):
            result = "đang giao"
        messages += [{"role": "assistant", "content": first.content},
                     {"role": "user", "content": [{"type": "tool_result", "tool_use_id": call.id,
                                                   "content": result}]}]
        traced_chat(tracer, client, model="claude-haiku-5-5", max_tokens=300, messages=messages)

for span in tracer.spans:
    indent = "" if span["parent"] is None else "  "
    print(f"{indent}{span['name']}  {span['duration']:.2f}s")
    for key, value in span["attributes"].items():
        if key.startswith(("gen_ai.usage", "app.", "gen_ai.response.finish")):
            print(f"{indent}    {key} = {value}")
```

```
invoke_agent support  1.75s
  chat claude-haiku-5-5  0.25s
      gen_ai.response.finish_reasons = ['tool_use']
      gen_ai.usage.input_tokens = 420
      gen_ai.usage.cache_read.input_tokens = 0
      gen_ai.usage.cache_write.input_tokens = 0
      gen_ai.usage.output_tokens = 40
      app.last_message = Đơn DH-7 của [email], gọi [phone] giúp mình
  execute_tool get_order  0.25s
  chat claude-haiku-5-5  0.25s
      gen_ai.response.finish_reasons = ['end_turn']
      gen_ai.usage.input_tokens = 480
      gen_ai.usage.cache_read.input_tokens = 400
      gen_ai.usage.cache_write.input_tokens = 0
      gen_ai.usage.output_tokens = 12
```

- Ba bước con nằm dưới `invoke_agent`: gọi mô hình, chạy công cụ, gọi mô hình.
- Lượt sau có `input_tokens = 480`: 80 token mới cộng 400 đọc từ cache.
- Chỉ lượt đầu bật `record_content`, và email, số điện thoại đã bị che.

## Bảng số

`analyze.py`:

```python
import json
import math

# USD cho một triệu token (vào, ra, đọc cache), trang giá xem ngày 2026-12-23; prompt tới 100.000 token.
PRICES = {"claude-haiku-5-5": (0.10, 0.50, 0.01), "claude-sonnet-5-6": (2.00, 10.00, 0.10)}


def cost(record: dict) -> float:
    """record: một lượt gọi. input_tokens đã gồm phần đọc cache; chưa tính phí ghi cache."""
    fresh = record["input_tokens"] - record["cache_read"]
    input_price, output_price, read_price = PRICES[record["model"]]
    return (fresh * input_price + record["cache_read"] * read_price
            + record["output_tokens"] * output_price) / 1_000_000


def percentile(values: list, percent: float) -> float:
    ordered = sorted(values)
    return ordered[max(0, math.ceil(len(ordered) * percent / 100) - 1)]


def summarize(records: list) -> dict:
    ok = [r for r in records if not r["error"]]
    rated = [r for r in ok if r["rating"] is not None]
    return {
        "requests": len(records),
        "error_rate": round(1 - len(ok) / len(records), 3),
        "p50_seconds": percentile([r["seconds"] for r in ok], 50),
        "p95_seconds": percentile([r["seconds"] for r in ok], 95),
        "cost_usd": round(sum(cost(r) for r in ok), 4),
        "rated": len(rated),
        "thumbs_down_rate": round(sum(r["rating"] == "down" for r in rated) / len(rated), 3) if rated else None,
    }


def load(path: str) -> list:
    with open(path, encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]
```

`dashboard.py` so hai phiên bản prompt:

```python
from analyze import load, summarize

records = load("traffic.jsonl")
for version in ("v1", "v2"):
    group = [r for r in records if r["prompt_version"] == version]
    print(version, summarize(group))
```

```
v1 {'requests': 100, 'error_rate': 0.03, 'p50_seconds': 1.37, 'p95_seconds': 4.45, 'cost_usd': 0.1155, 'rated': 26, 'thumbs_down_rate': 0.0}
v2 {'requests': 100, 'error_rate': 0.01, 'p50_seconds': 1.44, 'p95_seconds': 4.45, 'cost_usd': 0.0864, 'rated': 22, 'thumbs_down_rate': 0.5}
```

Đọc cẩn thận:

- `v2` rẻ hơn vì dữ liệu giả cho nó đọc cache 60% token vào.
- p95 bằng nhau, p50 gần nhau.
- `v2` bị chê 50% so với 0%, nhưng chỉ trên 22 và 26 lượt có phản hồi. Đủ để mở log xem, chưa đủ để kết luận.
- Công thức chưa tính phí **ghi** cache và coi lượt lỗi không tốn tiền. Đối chiếu với hóa đơn trước khi tin.

## Cùng làm (We Do): chi phí một lượt

```python
fresh = record["input_tokens"] - record["____"]
return (fresh * input_price + record["cache_read"] * ____
        + record["output_tokens"] * output_price) / ____
```

Gợi ý: token đọc cache có giá riêng; giá tính trên một triệu token.

Đáp án: `cache_read`, `read_price`, `1_000_000`.

## Tự làm (You Do)

1. `cost_by(records, key)`: chi phí theo mô hình hoặc phiên bản.
2. `slowest(records, limit)`: id các lượt chậm nhất để mở trace.
3. `review_queue(records)`: lượt lỗi hoặc bị chê cần người xem.
4. `alerts(summary, max_error_rate, max_p95)`: ngưỡng bị vượt.

Lời giải:

`answers.py`:

```python
"""Lời giải phần Tự làm."""
from analyze import cost


def cost_by(records: list, key: str) -> dict:
    totals = {}
    for record in records:
        if not record["error"]:
            totals[record[key]] = totals.get(record[key], 0.0) + cost(record)
    return totals


def slowest(records: list, limit: int) -> list[int]:
    return [r["id"] for r in sorted(records, key=lambda r: r["seconds"], reverse=True)[:limit]]


def review_queue(records: list) -> list[int]:
    """Lượt cần người xem: lỗi hoặc bị chê."""
    return [r["id"] for r in records if r["error"] or r["rating"] == "down"]


def alerts(summary: dict, max_error_rate: float, max_p95: float) -> list[str]:
    found = []
    if summary["error_rate"] > max_error_rate:
        found.append("error_rate")
    if summary["p95_seconds"] > max_p95:
        found.append("latency_p95")
    return found
```

Kiểm tra trong `test_answers.py`, gồm cả việc lỗi API chỉ ghi tên loại lỗi, không ghi thông báo.

# Lỗi hay gặp

**Chỉ nhìn trung bình.**

`misconception_average.py`:

```python
from analyze import percentile

seconds = [1.0] * 94 + [20.0] * 6
print(f"trung bình {sum(seconds) / len(seconds):.2f}s, p95 {percentile(seconds, 95):.0f}s")
```

```
trung bình 2.14s, p95 20s
```

6% khách chờ 20 giây mà trung bình chỉ hơn 2 giây. Sửa: theo dõi p95 hoặc p99.

**Tưởng che regex là sạch.**

`misconception_raw_log.py`:

```python
from telemetry import redact

message = "Mình là Code Ladder, 12 ngõ 5, số 0912 345 678, mail codeladder@example.com"
print("Ghi thẳng:  ", message)
print("Sau khi che:", redact(message))
```

```
Ghi thẳng:   Mình là Code Ladder, 12 ngõ 5, số 0912 345 678, mail codeladder@example.com
Sau khi che: Mình là Code Ladder, 12 ngõ 5, số [phone], mail [email]
```

Tên và địa chỉ vẫn còn. Sửa: mặc định không ghi nội dung.

**Đổi model mà quên bảng giá.**

`broken_traffic.py`:

```python
import sys

from analyze import cost

sys.tracebacklimit = 0

cost({"model": "claude-haiku-4-5", "input_tokens": 100, "cache_read": 0, "output_tokens": 10})
```

```
KeyError: 'claude-haiku-4-5'
```

Dừng với lỗi là tốt: tính giá 0 cho model lạ thì bảng chi phí sai mà không ai biết.

# Tóm tắt

- Trace cho biết một yêu cầu đã đi qua đâu.
- Theo quy ước chung; nhớ `input_tokens` gồm cả cache.
- Nhìn p95, không chỉ trung bình; tỉ lệ luôn kèm cỡ mẫu.
- Nội dung mặc định không ghi.
- Lượt lỗi và bị chê là nguồn việc mới cho bộ đánh giá.

Bài tiếp theo: `039-cost-latency-caching`, hạ các con số chi phí và độ trễ.
