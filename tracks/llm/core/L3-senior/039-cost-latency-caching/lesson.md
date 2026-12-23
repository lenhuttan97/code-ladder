---
title: "Chi phí và độ trễ: prompt caching và batch"
track: llm/core
level: L3
prereqs:
  - tracks/llm/core/L1-junior/015-tokens-and-cost
  - tracks/llm/core/L3-senior/038-llm-observability
status: verified
scene3d: null
sources:
  - https://platform.claude.com/docs/en/build-with-claude/prompt-caching  # thứ tự tiền tố, ngưỡng tối thiểu, thời hạn, usage (đọc 2026-12-23)
  - https://platform.claude.com/docs/en/build-with-claude/batch-processing  # Message Batches, custom_id, loại kết quả (đọc 2026-12-23)
  - https://platform.claude.com/docs/en/about-claude/pricing  # giá ghi, đọc cache và batch (đọc 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Sắp prompt để phần tĩnh được cache, và kiểm tra cache bằng `usage`.
2. Tính chi phí có ghi, đọc cache và giảm giá batch.
3. Gửi một batch, chờ, ghép kết quả theo `custom_id`.
4. Chứng minh tiết kiệm bằng số đo, không bằng cảm giác.

# Giải thích

Bài `015-tokens-and-cost` tính tiền theo token, bài `038-llm-observability` đo trên hệ thống chạy thật. Bài này hạ hai con số đó.

## Prompt caching

API xử lý prompt theo thứ tự `tools` → `system` → `messages`. Bạn đặt `cache_control` ở cuối phần giống nhau giữa các yêu cầu. Lần đầu **ghi** cache, lần sau cùng **tiền tố** thì **đọc**.

- Tiền tố phải giống **từng byte**. Đổi một ký tự ở trước là mất.
- Ghi cache 5 phút giá 1,25 lần giá vào; 1 giờ giá 2 lần. Đọc rẻ hơn nhiều: 0,05 lần với Sonnet 5.6, 0,1 lần với Haiku 5.5.
- Có ngưỡng tối thiểu: 512 token với Haiku 5.5, Sonnet 5.6, Opus 5.6. Ngắn hơn thì **không cache và không báo lỗi**.
- Entry chỉ dùng được sau khi yêu cầu đầu đã bắt đầu trả lời, nên đừng bắn song song khi cache còn trống.
- Xác nhận bằng `cache_creation_input_tokens` và `cache_read_input_tokens`.

## Message Batches

Việc không cần trả lời ngay (chấm eval, phân loại hàng loạt) gửi theo lô: giá bằng **50%**. Phần lớn xong dưới 1 giờ, hạn chót 24 giờ. Mỗi yêu cầu có `custom_id` (chữ, số, `_`, `-`, tối đa 64 ký tự). Kết quả **không theo thứ tự** và có bốn loại: `succeeded`, `errored`, `canceled`, `expired`. Dữ liệu được giữ tới 29 ngày, nên không hợp với yêu cầu không lưu dữ liệu.

## Thứ tự nên thử

Cắt token thừa (bài `034-context-engineering`), bật cache, chuyển việc không gấp sang batch. Sau đó mới đổi model hay giảm effort (bài `018-choosing-a-model`), và phải chạy lại đánh giá.

## Số trong bài từ đâu

- Cache và batch chạy bằng `anthropic` SDK thật với **server giả** `fake_claude.py`. `cachesim.py` **mô phỏng** luật trong tài liệu; token là ước lượng 4 ký tự một token. Nó cho thấy code đúng, không phải hóa đơn thật.
- Độ trễ là **đo thật** trên `llama3.1:8b` qua Ollama, chạy CPU. Ollama cũng dùng lại phần đầu đã xử lý, nhưng đó là cơ chế của máy cục bộ; thời gian trên Claude API sẽ khác.

# Ví dụ

## Ví dụ mẫu (I Do): ba câu hỏi, một bản quy định

`policy.py` tạo bản quy định dài dùng chung:

```python
"""Phần tĩnh dài mà mọi câu hỏi dùng chung."""
RULES = "\n".join(
    f"Điều {n}: đơn thuộc nhóm {n} được đổi trả trong {7 + n % 3} ngày nếu còn nguyên tem và hóa đơn."
    for n in range(1, 41)
)
SYSTEM = "Bạn là trợ lý cửa hàng, trả lời theo quy định sau.\n" + RULES
QUESTIONS = ["Đơn nhóm 3 đổi trong mấy ngày?", "Mất hóa đơn thì sao?", "Đơn nhóm 8 còn đổi được không?"]
```

`caching_demo.py` thử ba cách:

```python
import anthropic

from cachesim import CacheSim
from cost import cost
from fake_claude import FakeClaude
from policy import QUESTIONS, SYSTEM

MODEL = "claude-sonnet-5-6"


def system_blocks(style: str, turn: int) -> list:
    static = {"type": "text", "text": SYSTEM}
    if style == "không cache":
        return [static]
    static["cache_control"] = {"type": "ephemeral"}
    if style == "cache":
        return [static]
    return [{"type": "text", "text": f"Bây giờ là 10:00:0{turn}."}, static]  # giờ đứng trước phần tĩnh


def run(style: str) -> list:
    usages = []
    with FakeClaude([CacheSim()] * len(QUESTIONS)) as fake:  # một bộ nhớ cache chung cho ba lượt
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        for turn, question in enumerate(QUESTIONS):
            response = client.messages.create(
                model=MODEL, max_tokens=300, system=system_blocks(style, turn),
                messages=[{"role": "user", "content": question}])
            usages.append(response.usage.model_dump(exclude_none=True))
    return usages


if __name__ == "__main__":
    for style in ("không cache", "cache", "giờ đứng đầu"):
        usages = run(style)
        total = sum(cost(MODEL, usage) for usage in usages)
        print(f"{style}: tổng {total * 1000:.3f} USD cho 1.000 cuộc như vậy")
        for usage in usages:
            print(f"   mới {usage['input_tokens']:>5}  ghi {usage['cache_creation_input_tokens']:>5}"
                  f"  đọc {usage['cache_read_input_tokens']:>5}")
```

`cost.py`:

```python
# USD / 1 triệu token: (vào, ghi cache 5 phút, đọc cache, ra). Trang giá xem ngày 2026-12-23, prompt tới 100.000 token.
PRICES = {
    "claude-haiku-5-5": (0.10, 0.125, 0.01, 0.50),
    "claude-sonnet-5-6": (2.00, 2.50, 0.10, 10.00),
}
BATCH_DISCOUNT = 0.5


def cost(model: str, usage: dict, batch: bool = False) -> float:
    fresh, write, read, output = PRICES[model]
    total = (usage["input_tokens"] * fresh
             + usage.get("cache_creation_input_tokens", 0) * write
             + usage.get("cache_read_input_tokens", 0) * read
             + usage["output_tokens"] * output) / 1_000_000
    return total * BATCH_DISCOUNT if batch else total
```

```
không cache: tổng 7.086 USD cho 1.000 cuộc như vậy
   mới   882  ghi     0  đọc     0
   mới   879  ghi     0  đọc     0
   mới   882  ghi     0  đọc     0
cache: tổng 4.258 USD cho 1.000 cuộc như vậy
   mới    17  ghi   875  đọc     0
   mới    14  ghi     0  đọc   875
   mới    17  ghi     0  đọc   875
giờ đứng đầu: tổng 8.552 USD cho 1.000 cuộc như vậy
   mới    16  ghi   888  đọc     0
   mới    14  ghi   888  đọc     0
   mới    16  ghi   888  đọc     0
```

- Có cache: trả phí ghi một lần, hai lượt sau chỉ đọc. Tổng giảm khoảng 40%, vì token **ra** vẫn giữ nguyên giá.
- Chèn giờ lên đầu: mỗi lượt đều ghi, **đắt hơn không cache**.

## Cùng nguyên tắc, đo độ trễ thật

```python
def ask(system: str, question: str) -> dict:
    body = {"model": MODEL, "stream": False,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": question}],
            "options": {"temperature": 0, "seed": 1, "num_predict": 1, "num_ctx": 4096}}
    request = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(body).encode())
    with urllib.request.urlopen(request, timeout=600) as response:
        reply = json.load(response)
    return {"prompt_tokens": reply["prompt_eval_count"], "seconds": round(reply["prompt_eval_duration"] / 1e9, 2)}
```

```
llama3.1:8b, chạy ngày 2026-12-23, CPU
phần tĩnh đứng đầu:
   lượt 1: 999 token prompt, xử lý trong 50.40s
   lượt 2: 996 token prompt, xử lý trong  3.26s
   lượt 3: 999 token prompt, xử lý trong  2.06s
giờ đứng đầu:
   lượt 1: 1010 token prompt, xử lý trong 57.07s
   lượt 2: 1007 token prompt, xử lý trong 56.31s
   lượt 3: 1010 token prompt, xử lý trong 52.38s
```

Phần tĩnh đứng đầu: từ lượt 2 còn vài giây. Giờ đứng đầu: lượt nào cũng xử lý lại cả prompt. `record.py` ghi `latency.json`, `latency_report.py` in bảng trên. Chạy `python3 record.py` để đo lại trên máy bạn.

## Batch

`batch_demo.py`:

```python
import time

import anthropic

from batch_server import FakeBatches
from cost import cost

MODEL = "claude-haiku-5-5"
TICKETS = {"ticket-1": "Hàng chưa tới", "ticket-2": "Muốn đổi size", "ticket-3": ""}


def run_batch(client, tickets: dict, wait: float = 0.0) -> dict:
    batch = client.messages.batches.create(requests=[
        {"custom_id": key, "params": {"model": MODEL, "max_tokens": 50,
                                      "messages": [{"role": "user", "content": text}]}}
        for key, text in tickets.items()])
    while batch.processing_status != "ended":
        time.sleep(wait)  # thật thì đợi hàng phút
        batch = client.messages.batches.retrieve(batch.id)
    return {entry.custom_id: entry.result for entry in client.messages.batches.results(batch.id)}


if __name__ == "__main__":
    with FakeBatches() as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        results = run_batch(client, TICKETS)
    print("Thứ tự trả về:", list(results))
    total = {False: 0.0, True: 0.0}
    for key in TICKETS:
        result = results[key]
        if result.type != "succeeded":
            print(f"{key}: {result.type} ({result.error.error.type})")
            continue
        print(f"{key}: {result.message.content[0].text}")
        usage = result.message.usage.model_dump(exclude_none=True)
        for batch in total:
            total[batch] += cost(MODEL, usage, batch=batch)
    print(f"Gọi thường {total[False] * 1e6:.0f} USD, batch {total[True] * 1e6:.0f} USD cho một triệu lần như vậy")
```

```
Thứ tự trả về: ['ticket-3', 'ticket-2', 'ticket-1']
ticket-1: nhãn: shipping
ticket-2: nhãn: shipping
ticket-3: errored (invalid_request_error)
Gọi thường 300 USD, batch 150 USD cho một triệu lần như vậy
```

`ticket-3` cố ý để trống nên lỗi; hai yêu cầu kia không bị ảnh hưởng. Server giả nằm trong `batch_server.py`.

## Cùng làm (We Do): tính chi phí

```python
total = (usage["input_tokens"] * fresh
         + usage.get("cache_creation_input_tokens", 0) * ____
         + usage.get("cache_read_input_tokens", 0) * ____) / 1_000_000
return total * BATCH_DISCOUNT if ____ else total
```

Gợi ý: ba loại token vào có ba giá. (Token ra lược đi cho gọn.)

Đáp án: `write`, `read`, `batch`.

## Tự làm (You Do)

1. `reads_to_break_even(write, read)`: bao nhiêu lượt đọc thì cache bắt đầu rẻ hơn.
2. `split_batches(requests, max_count)`: chia lô.
3. `retry_ids(results)`: id nên gửi lại.
4. `hit_rate(usages)`: tỉ lệ token vào được đọc từ cache.

Lời giải:

`answers.py`:

```python
"""Lời giải phần Tự làm."""
import math


def reads_to_break_even(write_multiplier: float, read_multiplier: float) -> int:
    """Số lượt đọc tối thiểu để có cache rẻ hơn không cache. Đơn vị: giá một lần gửi thường."""
    # không cache: 1 + n; có cache: write + n * read
    return max(0, math.floor((write_multiplier - 1) / (1 - read_multiplier)) + 1)


def split_batches(requests: list, max_count: int) -> list:
    return [requests[i:i + max_count] for i in range(0, len(requests), max_count)]


def retry_ids(results: dict) -> list[str]:
    """custom_id gửi lại được: hết hạn, hoặc errored nhưng không phải do request sai."""
    return sorted(
        key for key, result in results.items()
        if result["type"] == "expired"
        or (result["type"] == "errored" and result["error_type"] != "invalid_request_error")
    )


def hit_rate(usages: list) -> float:
    read = sum(u.get("cache_read_input_tokens", 0) for u in usages)
    total = read + sum(u["input_tokens"] + u.get("cache_creation_input_tokens", 0) for u in usages)
    return read / total if total else 0.0
```

Kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Tiền tố quá ngắn.**

`misconception_short.py`:

```python
from cachesim import CacheSim

block = {"type": "text", "text": "Trả lời ngắn gọn. " * 20, "cache_control": {"type": "ephemeral"}}
body = {"model": "claude-sonnet-5-6", "system": [block], "messages": [{"role": "user", "content": "a"}]}
sim = CacheSim()
for turn in (1, 2):
    usage = sim(body)["usage"]
    print(f"lượt {turn}: ghi {usage['cache_creation_input_tokens']}, đọc {usage['cache_read_input_tokens']}")
```

```
lượt 1: ghi 0, đọc 0
lượt 2: ghi 0, đọc 0
```

Không lỗi, không tiết kiệm. Sửa: đọc `usage`, đừng tin là đã cache.

**Tưởng cache luôn rẻ hơn.**

`misconception_write.py`:

```python
from cost import cost

once = {"input_tokens": 1_000_000, "output_tokens": 0}
written = {"input_tokens": 0, "cache_creation_input_tokens": 1_000_000, "output_tokens": 0}
print(f"Gửi một lần, không cache: {cost('claude-sonnet-5-6', once):.2f} USD")
print(f"Gửi một lần, có ghi cache: {cost('claude-sonnet-5-6', written):.2f} USD")
```

```
Gửi một lần, không cache: 2.00 USD
Gửi một lần, có ghi cache: 2.50 USD
```

Prompt chỉ dùng một lần mà bật cache thì tốn thêm phí ghi.

**`custom_id` có dấu hoặc khoảng trắng.**

`broken_batch_id.py`:

```python
import sys

import anthropic

from batch_demo import run_batch
from batch_server import FakeBatches

sys.tracebacklimit = 0

with FakeBatches() as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    run_batch(client, {"đơn số 7": "Hàng chưa tới"})
```

```
anthropic.BadRequestError: 400 custom_id: String should match pattern (request_id: req_fake_0, path: /v1/messages/batches, type: invalid_request_error)
```

Ở đây server giả trả lỗi theo mẫu trong tài liệu. Sửa: dùng id của hệ thống, như `ticket-7`.

# Tóm tắt

- Tĩnh đứng trước, thay đổi đứng sau.
- Đọc `usage` để biết cache có chạy.
- Ghi cache đắt hơn gửi thường; chỉ lãi khi có đọc lại.
- Việc không gấp thì batch; ghép theo `custom_id`.
- So chi phí trước và sau trên cùng bộ yêu cầu, và chạy lại eval.

Bài tiếp theo: `040-multimodal-input`, đưa ảnh và PDF vào mô hình.
