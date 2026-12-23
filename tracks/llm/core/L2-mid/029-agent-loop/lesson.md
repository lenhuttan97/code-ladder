---
title: "Vòng lặp agent"
track: llm/core
level: L2
prereqs:
  - tracks/llm/core/L2-mid/028-tool-calling
status: verified
scene3d: null
sources:
  - https://www.anthropic.com/engineering/building-effective-agents
  - https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons  # các giá trị stop_reason (đọc 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết vòng lặp agent: gọi mô hình, chạy công cụ, lặp lại.
2. Dừng nó bằng giới hạn bước và phát hiện lặp.
3. Xử lý `stop_reason` khác `end_turn`.
4. Phân biệt workflow với agent và chọn cái đơn giản hơn khi đủ.

# Giải thích

Bài 028 chạy đúng một vòng. Câu "tổng tiền các đơn đang giao" cần nhiều vòng: liệt kê mã đơn, xem từng đơn, rồi cộng. Bạn không biết trước cần mấy vòng.

**Agent** là chương trình để mô hình tự chọn bước kế tiếp: gọi công cụ, xem kết quả, quyết định tiếp. **Workflow** là chương trình mà **code** định sẵn các bước, mô hình chỉ làm từng việc trong đó. Bài viết của Anthropic về xây agent phân biệt đúng như vậy, và khuyên chọn giải pháp đơn giản nhất đủ dùng.

| | Workflow | Agent |
|---|---|---|
| Ai chọn bước | code | mô hình |
| Số lượt gọi | biết trước | không biết trước |
| Hợp với | việc chia được thành bước cố định | việc mở, không đoán được đường đi |
| Giá phải trả | kém linh hoạt | chậm hơn, tốn hơn, lỗi cộng dồn |

## Vòng lặp

```text
lặp tối đa max_steps lần:
    gọi mô hình với lịch sử
    nếu stop_reason khác "tool_use": dừng
    chạy mọi công cụ được xin, thêm kết quả vào lịch sử
```

Một agent không có giới hạn thì không có gì bảo đảm nó dừng.

# Ví dụ

## Ví dụ mẫu (I Do): agent tra đơn hàng

`shop.py` có hai công cụ chỉ đọc, `list_orders` và `get_order`. Câu trả lời của mô hình đến từ server giả `fake_claude.py` theo kịch bản trong `script.py`; phần thật là vòng lặp và công cụ.

`agent.py`:

```python
def call_tool(functions, block):
    result = {"type": "tool_result", "tool_use_id": block.id}
    try:
        value = functions[block.name](**block.input)
    except (KeyError, TypeError, LookupError) as error:
        return {**result, "content": f"{type(error).__name__}: {error}", "is_error": True}
    return {**result, "content": json.dumps(value, ensure_ascii=False)}


def run_agent(client, task, tools, functions, max_steps=5, max_repeats=2):
    """At most `max_steps` model calls; stop when one identical tool call comes `max_repeats` + 1 times."""
    messages = [{"role": "user", "content": task}]
    trace, usage, seen = [], [], {}
    for step in range(1, max_steps + 1):
        response = client.messages.create(model=MODEL, max_tokens=1000, tools=tools, messages=messages)
        usage.append(response.usage.input_tokens)
        text = "".join(b.text for b in response.content if b.type == "text")
        if response.stop_reason != "tool_use":
            status = "done" if response.stop_reason == "end_turn" else response.stop_reason
            return Run(status, text, trace, usage)

        results = []
        for block in response.content:
            if block.type != "tool_use":
                continue
            key = (block.name, json.dumps(block.input, sort_keys=True))
            seen[key] = seen.get(key, 0) + 1
            if seen[key] > max_repeats:
                return Run("repeated_call", text, trace, usage)
            results.append(call_tool(functions, block))
            trace.append((step, block.name, block.input, results[-1]["content"]))
        messages += [{"role": "assistant", "content": response.content}, {"role": "user", "content": results}]
    return Run("max_steps", "", trace, usage)
```

Bốn quyết định đáng chú ý:

- `max_steps` đếm **lượt gọi mô hình**, thứ tốn tiền.
- Cùng công cụ, cùng tham số, lần thứ ba: dừng. Mô hình đang mắc kẹt.
- `status` nói vì sao dừng. Chỉ `done` là xong việc.
- `trace` ghi mọi lần gọi, để đọc lại khi kết quả lạ (bài 036 chấm cả đường đi).

`demo.py`:

```python
import anthropic

from agent import run_agent
from fake_claude import FakeClaude
from script import SUM_SHIPPING
from shop import FUNCTIONS, TOOLS

with FakeClaude(SUM_SHIPPING) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    run = run_agent(client, "Các đơn đang giao của tôi tổng bao nhiêu tiền?", TOOLS, FUNCTIONS)

for step, name, tool_input, result in run.trace:
    print(f"bước {step}: {name}({tool_input}) -> {result}")
print("trạng thái:", run.status)
print("đáp:", run.text)
print("token đầu vào mỗi lượt (ước lượng):", run.usage)
```

```
bước 1: list_orders({}) -> ["A100", "A101", "A102"]
bước 2: get_order({'order_id': 'A100'}) -> {"status": "shipping", "total": 250000}
bước 2: get_order({'order_id': 'A101'}) -> {"status": "delivered", "total": 90000}
bước 2: get_order({'order_id': 'A102'}) -> {"status": "shipping", "total": 410000}
trạng thái: done
đáp: Hai đơn đang giao (A100, A102), tổng 660.000 đồng.
token đầu vào mỗi lượt (ước lượng): [123, 184, 357]
```

Token đầu vào tăng mỗi lượt: lịch sử được gửi lại toàn bộ, gồm cả mọi kết quả công cụ. Agent mười bước đắt hơn mười câu hỏi rời nhiều.

## Khi nó không tự dừng

`limits.py`:

```python
import anthropic

from agent import run_agent
from fake_claude import FakeClaude, message, tool_use
from script import get
from shop import FUNCTIONS, TOOLS

stuck = [message(get("Z9"))] * 10
wandering = [message(tool_use("get_order", {"order_id": f"X{i}"}, id=f"t{i}")) for i in range(10)]

for label, replies in [("hỏi mãi một đơn", stuck), ("hỏi lan man", wandering)]:
    with FakeClaude(list(replies)) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        run = run_agent(client, "Đơn Z9 đâu?", TOOLS, FUNCTIONS)
    print(f"{label}: {run.status}, {len(run.usage)} lượt gọi mô hình, {len(run.trace)} lần chạy công cụ")
    print("   kết quả đầu:", run.trace[0][3])
```

```
hỏi mãi một đơn: repeated_call, 3 lượt gọi mô hình, 2 lần chạy công cụ
   kết quả đầu: LookupError: Không có đơn Z9.
hỏi lan man: max_steps, 5 lượt gọi mô hình, 5 lần chạy công cụ
   kết quả đầu: LookupError: Không có đơn X0.
```

Hai kiểu đi lạc, hai cái chặn khác nhau. Lặp y hệt bị bắt sớm; lan man mỗi lần một khác thì chỉ giới hạn bước bắt được.

## Workflow cho việc đã biết đường

Nếu chỉ cần phân loại rồi trả lời, đừng dùng agent:

```python
def route(client, question):
    label = ask(client, "Phân loại câu hỏi. Chỉ trả một từ: order hoặc other.", question).strip()
    label = label if label in PROMPTS else "other"  # the gate: code checks before going on
    return label, ask(client, PROMPTS[label], question)
```

`workflow.py` chạy hai câu:

```
Đơn A100 sao rồi? -> ('order', 'Đơn A100 đang giao.')
Mai có mưa không? -> ('other', 'Mình chỉ trả lời về đơn hàng.')
số lượt gọi: 4
```

Đúng hai lượt mỗi câu, và code kiểm nhãn trước khi đi tiếp (một "cổng").

## Cùng làm (We Do): thêm ngân sách token

Trong `run_agent`, ngay sau khi ghi `usage`:

```python
if sum(usage) > token_budget:
    return Run("____", text, trace, ____)
```

Gợi ý: trạng thái mới, và những gì người gọi cần để biết đã tốn bao nhiêu.

Đáp án: `over_budget` (hoặc tên tương tự, khác `done`) và `usage`. Lượt vừa rồi đã tốn tiền; ngân sách chỉ chặn lượt **sau**.

## Tự làm (You Do)

1. `calls_per_tool(trace)`: đếm số lần gọi từng công cụ.
2. `failed_calls(trace)`: những lần gọi trả về lỗi.
3. `over_budget(usage, limit)`: lượt gọi thứ mấy làm tổng token vượt ngân sách.

Lời giải (`exercises.py`, kiểm tra bằng `test_agent.py`):

```python
"""Solutions for the You Do exercises."""
from collections import Counter


def calls_per_tool(trace):
    return dict(Counter(name for _, name, _, _ in trace))


def failed_calls(trace):
    """(tool, input) for every call whose result is an error message."""
    return [(name, tool_input) for _, name, tool_input, result in trace if result.startswith(("KeyError", "TypeError", "LookupError"))]


def over_budget(usage, limit):
    """1-based model call at which the total of input tokens first passes `limit`, or None."""
    total = 0
    for call, tokens in enumerate(usage, 1):
        total += tokens
        if total > limit:
            return call
    return None
```

# Lỗi hay gặp

**Coi "không xin công cụ" là xong.**

`misconception_truncated.py`:

```python
import anthropic

from agent import MODEL
from fake_claude import FakeClaude, message, text

cut = message(text("Tổng tiền các đơn đang giao là 6"), stop_reason="max_tokens")

with FakeClaude([cut]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    response = client.messages.create(model=MODEL, max_tokens=8, messages=[{"role": "user", "content": "Tổng?"}])
    if response.stop_reason != "tool_use":  # "not asking for a tool" is read as "finished"
        print("đáp:", response.content[-1].text)
    print("stop_reason:", response.stop_reason)
```

```
đáp: Tổng tiền các đơn đang giao là 6
stop_reason: max_tokens
```

Câu trả lời bị cắt ở `max_tokens` được in như kết quả: "tổng là 6". Kiểm `stop_reason == "end_turn"`; còn `max_tokens`, `refusal` và các giá trị khác phải xử lý riêng.

**Để công cụ ném lỗi ra khỏi vòng lặp.**

`broken_tool_crash.py`:

```python
import sys

import anthropic

from agent import run_agent
from fake_claude import FakeClaude, message, tool_use
from shop import TOOLS

sys.tracebacklimit = 0


def get_order(order_id):
    raise ConnectionError("database is down")


with FakeClaude([message(tool_use("get_order", {"order_id": "A100"}))]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    run_agent(client, "Đơn A100?", TOOLS, {"get_order": get_order})
```

```
ConnectionError: database is down
```

`call_tool` chỉ bắt các lỗi do tham số và dữ liệu. Lỗi hạ tầng như mất kết nối làm cả lần chạy sập, mất hết `trace`. Quyết định có chủ đích: bắt thêm và trả `is_error`, hoặc dừng với một `status` riêng; đừng để mặc.

**Dùng agent cho việc hai bước cố định.** Trả tiền cho sự linh hoạt không dùng tới, và khó test hơn workflow.

**Để agent tự làm việc không hoàn tác được.** Hai công cụ ở đây chỉ đọc. Công cụ xóa, gửi, trả tiền cần người duyệt trước khi chạy.

# Tóm tắt

- Agent: mô hình chọn bước; workflow: code chọn bước. Chọn cái đơn giản đủ dùng.
- Luôn có giới hạn bước; thêm phát hiện lặp và ngân sách token.
- Chỉ `end_turn` là xong; ghi `status` và `trace`.
- Lịch sử gửi lại mỗi lượt nên chi phí tăng theo số bước.

Bài tiếp theo: `030-mcp`, chuẩn chung để nối công cụ vào ứng dụng AI.
