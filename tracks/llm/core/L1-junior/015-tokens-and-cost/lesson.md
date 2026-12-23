---
title: "Token, chi phí và context window"
track: llm/core
level: L1
prereqs:
  - tracks/llm/core/L1-junior/013-call-model-api
status: verified
scene3d: null
sources:
  - https://platform.claude.com/docs/en/build-with-claude/token-counting
  - https://platform.claude.com/docs/en/build-with-claude/context-windows
  - https://platform.claude.com/docs/en/about-claude/pricing  # giá từng mô hình, ghi trong bài với ngày xem 2026-12-23
  - https://platform.claude.com/docs/en/build-with-claude/preserved-thinking/prefix-checks  # vì sao cắt lịch sử cần bỏ các khối thinking
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Đếm token trước khi gửi và đọc `usage` sau khi gửi.
2. So số token của cùng một ý bằng tiếng Việt và tiếng Anh.
3. Ước lượng chi phí một lượt gọi và một tháng.
4. Cắt lịch sử hội thoại cho vừa một ngân sách token mà vẫn giữ câu mới nhất.

# Giải thích

Bài `003-llm-limits` cho biết **cửa sổ ngữ cảnh** (context window) có hạn, và `013-call-model-api` cho biết mỗi lượt bạn gửi lại cả lịch sử. Bài này đo hai thứ đó bằng số.

## Token không phải từ

Mỗi mô hình có **tokenizer** riêng cắt văn bản thành token. Cùng một câu, hai mô hình có thể ra hai con số. Với Claude, cách đúng là hỏi endpoint đếm token: `client.messages.count_tokens(model=..., messages=...)`. Nó miễn phí (có giới hạn tốc độ riêng) và trả **ước lượng**; số tính tiền là `usage` trong response. Đừng dùng tokenizer của hãng khác để đoán số token của Claude. Tài liệu cũng lưu ý các mô hình từ Claude 4.7 đếm ra nhiều hơn các mô hình cũ khoảng 30% cho cùng văn bản.

## Tính tiền

Giá tính theo **một triệu token**, đầu vào và đầu ra khác giá; đầu ra đắt hơn. Một lượt:

```text
chi phí = (token vào × giá vào + token ra × giá ra) / 1.000.000
```

Token suy nghĩ (thinking) cũng tính như token ra.

## Cửa sổ ngữ cảnh

Toàn bộ request (system, lịch sử, định nghĩa công cụ) cộng phần mô hình sắp viết phải nằm trong cửa sổ. Nhiều mô hình Claude hiện tại có cửa sổ 1 triệu token, nhưng nhiều hơn không tự động tốt hơn: càng dài càng tốn tiền và chất lượng có thể giảm. Vì vậy ứng dụng thường đặt **ngân sách** riêng và cắt lịch sử.

## Số trong bài này từ đâu

- So tiếng Việt và tiếng Anh: đo **thật** bằng tokenizer của `llama3.1:8b` và `qwen2.5-coder:1.5b-base` chạy trên Ollama, lưu trong `token_counts.json`. Đây không phải tokenizer của Claude.
- `count_tokens` và `usage` trong `usage_demo.py`: từ server giả `fake_claude.py` (ước lượng 4 ký tự một token, `usage` viết sẵn).
- Giá: trang giá chính thức, xem ngày 2026-12-23. Giá đổi, hãy xem lại trước khi dùng.

Cài: `pip install -r requirements.txt`. Đo lại: `python3 measure_tokens.py` khi Ollama đang chạy và đã có hai mô hình.

# Ví dụ

## Ví dụ mẫu (I Do): tiếng Việt tốn hơn bao nhiêu

`measure_tokens.py` gửi 6 cặp câu cùng nghĩa vào Ollama và đọc `prompt_eval_count`, trừ đi token mở đầu:

```python
def count(model: str, text: str) -> int:
    body = {"model": model, "prompt": text, "raw": True, "stream": False, "options": {"num_predict": 1}}
    request = urllib.request.Request(f"{OLLAMA}/api/generate", json.dumps(body).encode())
    with urllib.request.urlopen(request, timeout=600) as response:
        return json.load(response)["prompt_eval_count"]


def main():
    result = {"measured_on": datetime.date.today().isoformat(), "models": {}}
    for model in MODELS:
        start = count(model, "a") - 1  # token đánh dấu đầu văn bản mà Ollama thêm vào
        result["models"][model] = [
            {"vi": vi, "en": en, "vi_tokens": count(model, vi) - start, "en_tokens": count(model, en) - start}
            for vi, en in PAIRS
        ]
    with open("token_counts.json", "w", encoding="utf-8") as output:
        json.dump(result, output, ensure_ascii=False, indent=1)
```

`compare.py` đọc kết quả đã lưu:

```python
import json

data = json.load(open("token_counts.json", encoding="utf-8"))
print("Đo ngày", data["measured_on"])
for model, rows in data["models"].items():
    print(f"\n{model}")
    for language in ("vi", "en"):
        tokens = sum(row[f"{language}_tokens"] for row in rows)
        words = sum(len(row[language].split()) for row in rows)
        print(f"  {language}: {tokens} token, {words} từ, {tokens / words:.2f} token/từ")
    print(f"  tiếng Việt / tiếng Anh: {sum(r['vi_tokens'] for r in rows) / sum(r['en_tokens'] for r in rows):.2f}")
```

```
Đo ngày 2026-12-23

llama3.1:8b
  vi: 82 token, 65 từ, 1.26 token/từ
  en: 56 token, 47 từ, 1.19 token/từ
  tiếng Việt / tiếng Anh: 1.46

qwen2.5-coder:1.5b-base
  vi: 87 token, 65 từ, 1.34 token/từ
  en: 56 token, 47 từ, 1.19 token/từ
  tiếng Việt / tiếng Anh: 1.55
```

Trên 6 cặp câu này, tiếng Việt tốn khoảng 1,5 lần token tiếng Anh cho cùng một ý. Phần lớn chênh lệch đến từ việc tiếng Việt cần nhiều "từ" hơn (mỗi âm tiết cách nhau một dấu cách) và có dấu. Đây là mẫu nhỏ và hai tokenizer cụ thể; muốn biết con số cho Claude và văn bản của bạn thì dùng `count_tokens`.

## Chi phí một tháng

`cost.py`:

```python
# USD cho một triệu token (vào, ra). Trang giá chính thức, xem ngày 2026-12-23.
PRICES = {
    "claude-opus-5-6": (4.00, 20.00),
    "claude-sonnet-5-6": (2.00, 10.00),
    "claude-haiku-5-5": (0.10, 0.50),  # prompt tới 100.000 token
}
HAIKU_LONG = (0.50, 2.50)  # prompt trên 100.000 token


def cost(model: str, input_tokens: int, output_tokens: int) -> float:
    input_price, output_price = PRICES[model]
    if model == "claude-haiku-5-5" and input_tokens > 100_000:
        input_price, output_price = HAIKU_LONG
    return (input_tokens * input_price + output_tokens * output_price) / 1_000_000


if __name__ == "__main__":
    # Một trợ lý: 2.000 token vào, 500 token ra, 10.000 lượt mỗi ngày.
    for model in PRICES:
        one = cost(model, 2_000, 500)
        print(f"{model:18} {one:.5f} USD/lượt  {one * 10_000 * 30:8,.0f} USD/tháng")
```

```
claude-opus-5-6    0.01800 USD/lượt     5,400 USD/tháng
claude-sonnet-5-6  0.00900 USD/lượt     2,700 USD/tháng
claude-haiku-5-5   0.00045 USD/lượt       135 USD/tháng
```

Cùng khối lượng, ba mô hình chênh nhau 40 lần. Mô hình rẻ chỉ đáng dùng nếu nó làm được việc (bài `018-choosing-a-model`).

## Đếm trước, đọc sau

```python
import anthropic

from cost import cost
from fake_claude import FakeClaude, message, text

MODEL = "claude-sonnet-5-6"
messages = [{"role": "user", "content": "Tóm tắt giúp mình chính sách đổi trả."}]

reply = message(text("Đổi trả trong 7 ngày."), usage={"input_tokens": 1200, "output_tokens": 350})
with FakeClaude([reply]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    estimate = client.messages.count_tokens(model=MODEL, messages=messages)
    response = client.messages.create(model=MODEL, max_tokens=500, messages=messages)

print("count_tokens trước khi gửi (server giả ước lượng):", estimate.input_tokens)
used = response.usage
print("usage sau khi gửi:", used.input_tokens, "vào,", used.output_tokens, "ra")
print(f"Chi phí: {cost(MODEL, used.input_tokens, used.output_tokens):.4f} USD")
```

```
count_tokens trước khi gửi (server giả ước lượng): 21
usage sau khi gửi: 1200 vào, 350 ra
Chi phí: 0.0059 USD
```

Số `count_tokens` và `usage` khác xa vì cả hai do server giả viết. Với API thật chúng gần nhau, và `usage` là con số bị tính tiền.

## Cắt lịch sử

`trim.py`:

```python
def trim(messages: list, budget: int, count) -> list:
    """Bỏ cặp hỏi-đáp cũ nhất tới khi vừa ngân sách. Câu hỏi mới nhất luôn được giữ.

    messages luân phiên user, assistant và kết thúc bằng user; count(messages) trả số token.
    """
    kept = list(messages)
    while len(kept) > 1 and count(kept) > budget:
        kept = kept[2:]
    return kept


def rough_count(messages: list) -> int:
    return sum(len(m["content"]) for m in messages) // 4


if __name__ == "__main__":
    history = []
    for turn in range(1, 5):
        history += [{"role": "user", "content": f"Câu hỏi {turn}. " + "x" * 80},
                    {"role": "assistant", "content": f"Trả lời {turn}. " + "y" * 120}]
    history.append({"role": "user", "content": "Câu hỏi 5."})

    for budget in (1000, 150, 10):
        kept = trim(history, budget, rough_count)
        print(f"ngân sách {budget:4}: giữ {len(kept)} tin, {rough_count(kept)} token, mở đầu: {kept[0]['content'][:10]!r}")
```

```
ngân sách 1000: giữ 9 tin, 224 token, mở đầu: 'Câu hỏi 1.'
ngân sách  150: giữ 5 tin, 113 token, mở đầu: 'Câu hỏi 3.'
ngân sách   10: giữ 1 tin, 2 token, mở đầu: 'Câu hỏi 5.'
```

`trim` bỏ từng **cặp** user, assistant cũ nhất, để danh sách vẫn mở đầu bằng `user`. Câu hỏi mới nhất luôn ở lại, kể cả khi một mình nó đã vượt ngân sách.

Hai lưu ý khi dùng thật. `count` ở đây là ước lượng; thay bằng `count_tokens`. Và nếu lịch sử chứa khối `thinking`, sửa phần đầu có thể làm API từ chối các khối đó; khi cắt, hãy bỏ các khối thinking và giữ phần chữ.

## Cùng làm (We Do): câu trả lời cũng chiếm chỗ

```python
def fits(input_tokens: int, max_tokens: int, context_window: int) -> bool:
    return ____ + ____ <= context_window
```

Gợi ý: cửa sổ phải chứa cả câu hỏi lẫn câu sắp viết.

Đáp án: `input_tokens`, `max_tokens`. Đây là cách tính chặt; API của các mô hình mới vẫn nhận request vượt tổng này và dừng với `stop_reason` là `model_context_window_exceeded` nếu thật sự hết chỗ.

## Tự làm (You Do)

1. `daily_cost(model, input_tokens, output_tokens, calls)`: chi phí một ngày.
2. `cheapest(models, input_tokens, output_tokens)`: tên mô hình rẻ nhất cho khối lượng đó.
3. `fits(...)` như phần trên.
4. `trim_keep_first(messages, budget, count)`: giống `trim` nhưng luôn giữ cặp đầu tiên.

Lời giải:

`answers.py`:

```python
"""Lời giải phần Tự làm."""
from cost import cost


def daily_cost(model: str, input_tokens: int, output_tokens: int, calls: int) -> float:
    return cost(model, input_tokens, output_tokens) * calls


def cheapest(models: list, input_tokens: int, output_tokens: int) -> str:
    return min(models, key=lambda model: cost(model, input_tokens, output_tokens))


def fits(input_tokens: int, max_tokens: int, context_window: int) -> bool:
    return input_tokens + max_tokens <= context_window


def trim_keep_first(messages: list, budget: int, count) -> list:
    """Giữ cặp đầu tiên (thường nêu bối cảnh), bỏ các cặp cũ sau nó."""
    head, rest = messages[:2], messages[2:]
    while len(rest) > 1 and count(head + rest) > budget:
        rest = rest[2:]
    return head + rest
```

Chúng được kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Coi một từ là một token.**

`misconception_words.py`:

```python
import json

rows = json.load(open("token_counts.json", encoding="utf-8"))["models"]["llama3.1:8b"]
words = sum(len(row["vi"].split()) for row in rows)
tokens = sum(row["vi_tokens"] for row in rows)
print(f"Coi mỗi từ là một token: {words}")
print(f"Đếm bằng tokenizer llama3.1: {tokens} (nhiều hơn {tokens / words - 1:.0%})")
```

```
Coi mỗi từ là một token: 65
Đếm bằng tokenizer llama3.1: 82 (nhiều hơn 26%)
```

Ngân sách tính kiểu này sẽ thiếu. Sửa: đếm bằng công cụ của đúng mô hình.

**Chỉ tính tiền đầu vào.**

`misconception_input_only.py`:

```python
from cost import PRICES, cost

model, input_tokens, output_tokens = "claude-sonnet-5-6", 2_000, 500
print(f"Chỉ tính đầu vào: {input_tokens * PRICES[model][0] / 1_000_000:.4f} USD")
print(f"Tính cả đầu ra:   {cost(model, input_tokens, output_tokens):.4f} USD")
```

```
Chỉ tính đầu vào: 0.0040 USD
Tính cả đầu ra:   0.0090 USD
```

Đầu ra ít token hơn nhưng giá mỗi token gấp 5.

**Giữ "n tin gần nhất".**

`misconception_slice.py`:

```python
history = [
    {"role": "user", "content": "Mình dị ứng đậu phộng."},
    {"role": "assistant", "content": "Mình đã ghi nhớ."},
    {"role": "user", "content": "Hôm nay trời nóng nhỉ."},
    {"role": "assistant", "content": "Nóng thật."},
    {"role": "user", "content": "Gợi ý cho mình một món tráng miệng."},
]

sent = history[-3:]  # "giữ 3 tin gần nhất cho rẻ"
for message in sent:
    print(f"{message['role']}: {message['content']}")
```

```
user: Hôm nay trời nóng nhỉ.
assistant: Nóng thật.
user: Gợi ý cho mình một món tráng miệng.
```

Điều quan trọng nhất (dị ứng đậu phộng) đã bị cắt, và mô hình không còn cách nào biết. Sửa: thông tin phải luôn có thì đặt vào `system`, hoặc giữ riêng như `trim_keep_first`.

**Tra giá mô hình không có trong bảng.**

`broken_unknown_model.py`:

```python
import sys

from cost import cost

sys.tracebacklimit = 0

cost("claude-haiku-4-5", 1000, 100)
```

```
KeyError: 'claude-haiku-4-5'
```

Báo lỗi ở đây là đúng: thà dừng còn hơn tính bằng giá đoán.

# Tóm tắt

- Token do tokenizer quyết định; đếm bằng `count_tokens` của đúng mô hình.
- Đo trên mẫu này, tiếng Việt tốn khoảng 1,5 lần token tiếng Anh.
- Chi phí = token vào × giá vào + token ra × giá ra.
- Cắt lịch sử theo cặp, giữ câu mới nhất, và cất riêng điều không được quên.

Bài tiếp theo: `016-prompting-in-code`, viết prompt thành code có phiên bản.
