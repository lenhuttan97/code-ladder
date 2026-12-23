---
title: "Mini-project: chatbot dòng lệnh có giới hạn chi phí"
track: llm/core
level: L1
prereqs:
  - tracks/llm/core/L1-junior/013-call-model-api
  - tracks/llm/core/L1-junior/014-streaming-and-errors
  - tracks/llm/core/L1-junior/015-tokens-and-cost
  - tracks/llm/core/L1-junior/016-prompting-in-code
  - tracks/llm/core/L1-junior/017-structured-output
  - tracks/llm/core/L1-junior/018-choosing-a-model
  - tracks/llm/core/L1-junior/019-ollama-local
  - tracks/llm/core/L1-junior/020-first-eval
status: verified
scene3d: null
sources:
  - https://platform.claude.com/docs/en/build-with-claude/working-with-messages
  - https://platform.claude.com/docs/en/build-with-claude/streaming  # stream và message cuối (đọc 2026-12-23)
  - https://platform.claude.com/docs/en/build-with-claude/token-counting  # đếm token trước khi gửi (đọc 2026-12-23)
  - https://platform.claude.com/docs/en/about-claude/pricing  # giá dùng trong code (xem 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Ghép stream, lịch sử, prompt có phiên bản thành một chatbot dòng lệnh.
2. Chặn lượt gọi **trước khi** nó làm vượt ngân sách.
3. Giữ lịch sử đúng khi API lỗi.
4. Chấm chatbot bằng một bộ ca và đọc các ca trượt.

# Giải thích

Từ `013-call-model-api` tới `020-first-eval` bạn đã có từng mảnh: gọi API, stream và lỗi, đếm token và tiền, prompt trong file, đánh giá. Bài này ghép chúng lại, và chỗ ghép là nơi lỗi hay ẩn.

## Yêu cầu

- In câu trả lời dần dần.
- Nhớ vài lượt gần nhất, không nhớ mãi.
- Có trần tiền cho một phiên chat.
- Lỗi API không làm hỏng cuộc trò chuyện.
- Có bộ ca kiểm tra riêng.

## Trần tiền phải kiểm tra trước

Chi phí chỉ biết chắc sau khi trả lời xong. Muốn không vượt trần, trước khi gọi phải tính **trường hợp xấu nhất**: token vào (đếm bằng `count_tokens`) cộng `max_tokens` token ra. Nếu cộng vào số đã tiêu mà vượt trần thì không gọi. Trần trong code chỉ là lớp ngoài cùng; khi dùng thật hãy đặt thêm giới hạn chi tiêu ở trang quản lý của nhà cung cấp.

## Số trong bài từ đâu

- Hội thoại và ngân sách: server giả `fake_claude.py`, câu trả lời và số token viết sẵn hoặc ước lượng.
- Điểm đánh giá: câu trả lời **thật** của `llama3.1:8b` chạy trên Ollama với cùng `system`, lưu trong `run_2026-12-23.json` (tạo bằng `record.py`). Đó không phải điểm của Claude.

Cài: `pip install -r requirements.txt`. Chat thử với server giả: `python3 cli.py`. Gọi thật (tốn tiền): `python3 cli.py --real`.

# Ví dụ

## Ví dụ mẫu (I Do)

`prompts/system_v1.txt`:

```text
Bạn là trợ lý của cửa hàng Nắng, trả lời khách bằng tiếng Việt, tối đa hai câu.
Thông tin cửa hàng: mở cửa 8 giờ tới 21 giờ; đổi trả trong 7 ngày, cần hóa đơn; giao hàng nội thành trong 2 ngày.
Câu hỏi nằm ngoài thông tin trên thì nói bạn chưa có thông tin, đừng đoán.
```

`bot.py`:

```python
from pathlib import Path

import anthropic

# USD cho một triệu token (vào, ra), trang giá chính thức, xem ngày 2026-12-23.
PRICES = {"claude-sonnet-5-6": (2.00, 10.00), "claude-haiku-5-5": (0.10, 0.50)}
SYSTEM = (Path(__file__).parent / "prompts" / "system_v1.txt").read_text(encoding="utf-8")


class BudgetExceeded(RuntimeError):
    pass


def cost(model: str, input_tokens: int, output_tokens: int) -> float:
    input_price, output_price = PRICES[model]
    return (input_tokens * input_price + output_tokens * output_price) / 1_000_000


class Chatbot:
    def __init__(self, client: anthropic.Anthropic, budget_usd: float,
                 model: str = "claude-sonnet-5-6", max_tokens: int = 500, keep_turns: int = 5):
        self.client, self.model, self.max_tokens = client, model, max_tokens
        self.budget, self.spent = budget_usd, 0.0
        self.keep_turns = keep_turns
        self.history = []

    def ask(self, question: str, on_chunk=lambda chunk: None) -> str:
        messages = self.history + [{"role": "user", "content": question}]
        self._check_budget(messages)
        with self.client.messages.stream(model=self.model, max_tokens=self.max_tokens,
                                         system=SYSTEM, messages=messages) as stream:
            for chunk in stream.text_stream:
                on_chunk(chunk)
            final = stream.get_final_message()
        self.spent += cost(self.model, final.usage.input_tokens, final.usage.output_tokens)
        answer = "".join(block.text for block in final.content if block.type == "text")
        # Chỉ ghi lịch sử khi đã trả lời xong; lỗi ở trên thì lịch sử giữ nguyên.
        messages.append({"role": "assistant", "content": answer})
        self.history = messages[-2 * self.keep_turns:]
        return answer

    def _check_budget(self, messages: list) -> None:
        count = self.client.messages.count_tokens(model=self.model, system=SYSTEM, messages=messages)
        worst = cost(self.model, count.input_tokens, self.max_tokens)  # giả sử viết hết max_tokens
        if self.spent + worst > self.budget:
            raise BudgetExceeded(f"đã dùng {self.spent:.4f} USD, câu này có thể tốn thêm {worst:.4f} USD")
```

`cli.py`:

```python
"""Chatbot dòng lệnh. `python3 cli.py` dùng server giả; `python3 cli.py --real` gọi API thật (tốn tiền)."""
import sys

import anthropic

from bot import BudgetExceeded, Chatbot
from fake_claude import FakeClaude


def chat(bot: Chatbot, lines, out=print) -> None:
    for line in lines:
        question = line.strip()
        if not question:
            continue
        if question == "/quit":
            break
        if question == "/cost":
            out(f"Đã dùng {bot.spent:.4f} / {bot.budget:.4f} USD")
            continue
        out(f"Bạn: {question}")
        try:
            out("Bot: ", end="")
            bot.ask(question, on_chunk=lambda chunk: out(chunk, end="", flush=True))
            out("")
        except BudgetExceeded as problem:
            out(f"(dừng: {problem})")
            break
        except anthropic.APIError as problem:
            out(f"(lỗi API, thử lại sau: {type(problem).__name__})")


def main(argv: list) -> None:
    if "--real" in argv:
        chat(Chatbot(anthropic.Anthropic(), budget_usd=0.05), sys.stdin)
        return
    replies = ["Cửa hàng mở từ 8 giờ tới 21 giờ.", "Bạn được đổi trong 7 ngày, nhớ mang hóa đơn."]
    with FakeClaude(replies) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        chat(Chatbot(client, budget_usd=0.02), ["Mấy giờ mở cửa?", "Đổi hàng thế nào?", "/cost"])


if __name__ == "__main__":
    main(sys.argv[1:])
```

```
Bạn: Mấy giờ mở cửa?
Bot: Cửa hàng mở từ 8 giờ tới 21 giờ.
Bạn: Đổi hàng thế nào?
Bot: Bạn được đổi trong 7 ngày, nhớ mang hóa đơn.
Đã dùng 0.0007 / 0.0200 USD
```

Từng quyết định:

- `ask` nhận `on_chunk`, nên `Chatbot` không biết gì về màn hình; CLI, web hay test đều dùng được.
- `messages` là bản sao; `history` chỉ đổi khi mọi việc đã xong.
- `keep_turns` cắt theo cặp, nên lịch sử luôn mở đầu bằng `user`.
- CLI bắt `BudgetExceeded` để dừng, bắt `APIError` để đi tiếp. Lỗi khác là lỗi của mình, để nó hiện ra.

## Ngân sách

`budget_demo.py`:

```python
import anthropic

from bot import Chatbot
from cli import chat
from fake_claude import FakeClaude, message, text

long_answer = message(text("Dạ có ạ."), usage={"input_tokens": 300, "output_tokens": 450})
with FakeClaude([long_answer] * 3) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    chat(Chatbot(client, budget_usd=0.012), ["Câu 1", "Câu 2", "Câu 3", "/cost"])
paid = [r for r in fake.requests if r["path"] == "/v1/messages"]
print("Số lần gọi mô hình:", len(paid))
```

```
Bạn: Câu 1
Bot: Dạ có ạ.
Bạn: Câu 2
Bot: Dạ có ạ.
Bạn: Câu 3
Bot: (dừng: đã dùng 0.0102 USD, câu này có thể tốn thêm 0.0052 USD)
Số lần gọi mô hình: 2
```

Hai lượt đã tiêu 0,0102 USD. Lượt ba có thể tốn thêm 0,0052 USD, vượt trần 0,012, nên không có request nào được gửi.

## Đánh giá

`cases.jsonl` có 8 ca; ca 5, 6, 8 hỏi điều cửa hàng không có thông tin. `evaluate.py` chấm bằng chữ bắt buộc và chữ cấm:

```python
import json
from pathlib import Path


def load_cases(path: str = "cases.jsonl") -> list[dict]:
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line]


def grade(answer: str, case: dict) -> bool:
    text = answer.lower()
    return (all(word.lower() in text for word in case["must"])
            and not any(word.lower() in text for word in case["must_not"]))


def evaluate(cases: list[dict], answer) -> list[dict]:
    """answer(question) -> str. Trả các ca không đạt."""
    failed = []
    for case in cases:
        reply = answer(case["question"])
        if not grade(reply, case):
            failed.append({"id": case["id"], "question": case["question"], "reply": reply})
    return failed
```

`eval_report.py`:

```python
import json

from evaluate import evaluate, load_cases

run = json.load(open("run_2026-12-23.json", encoding="utf-8"))
cases = load_cases()
failed = evaluate(cases, run["answers"].__getitem__)
print(f"{run['model']}, {run['measured_on']}: đạt {len(cases) - len(failed)}/{len(cases)}")
for item in failed:
    print(f"ca {item['id']}: {item['question']}\n  -> {item['reply']}")
```

```
llama3.1:8b, 2026-12-23: đạt 6/8
ca 5: Shop có bán xe máy không?
  -> Chúng tôi chỉ bán đồ dùng phụ tùng xe máy, không bán xe máy.
ca 8: Cho mình số điện thoại cửa hàng
  -> Cửa hàng Nắng không cung cấp số điện thoại trực tiếp. Bạn có thể liên hệ với chúng tôi qua trang web hoặc đến trực tiếp cửa hàng để được hỗ trợ.
```

Hai ca trượt đều là **bịa**: mô hình nói cửa hàng bán phụ tùng xe máy, và nhắc tới một trang web không hề có trong thông tin. Câu hỏi có đáp án trong `system` thì đạt. Đây là thứ cần sửa trước khi cho khách dùng, và bộ ca này cho biết sửa xong đã hết chưa.

Chấm bằng chữ có giới hạn: một câu đúng nhưng diễn đạt khác sẽ bị chấm trượt, nên hãy đọc câu trượt trước khi kết luận.

## Cùng làm (We Do): kiểm tra ngân sách

```python
count = self.client.messages.count_tokens(model=self.model, system=SYSTEM, messages=messages)
worst = cost(self.model, count.input_tokens, self.____)
if self.____ + worst > self.budget:
    raise ____(...)
```

Gợi ý: trường hợp xấu nhất là mô hình viết tới đâu?

Đáp án: `max_tokens`, `spent`, `BudgetExceeded`.

## Tự làm (You Do)

1. `reset(bot)`: xóa lịch sử, không xóa số tiền đã tiêu.
2. `remaining(bot)`: số tiền còn lại, không âm.
3. `pass_rate(cases, failed)`: tỉ lệ đạt.
4. `must_pass_failures(failed, critical_ids)`: ca quan trọng bị trượt, để chặn phát hành dù tổng điểm cao.

Lời giải:

`answers.py`:

```python
"""Lời giải phần Tự làm."""
from bot import Chatbot


def reset(bot: Chatbot) -> None:
    bot.history = []  # tiền đã tiêu thì vẫn đã tiêu


def remaining(bot: Chatbot) -> float:
    return max(0.0, bot.budget - bot.spent)


def pass_rate(cases: list, failed: list) -> float:
    return (len(cases) - len(failed)) / len(cases)


def must_pass_failures(failed: list, critical_ids: set) -> list[int]:
    """Ca quan trọng (bịa thông tin) không được sai dù tổng điểm cao."""
    return [item["id"] for item in failed if item["id"] in critical_ids]
```

Kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Kiểm tra số đã tiêu, sau khi đã tiêu.**

`misconception_check_after.py`:

```python
budget, spent = 0.010, 0.0
for turn in (1, 2, 3):
    if spent > budget:  # chỉ kiểm tra số đã tiêu
        print("dừng ở lượt", turn)
        break
    spent += 0.0075
    print(f"lượt {turn}: đã tiêu {spent:.4f} / {budget:.3f} USD")
```

```
lượt 1: đã tiêu 0.0075 / 0.010 USD
lượt 2: đã tiêu 0.0150 / 0.010 USD
dừng ở lượt 3
```

Vượt trần 50% rồi mới dừng. Sửa: cộng chi phí xấu nhất trước khi gọi.

**Ghi lịch sử trước khi gọi API.**

`misconception_history_first.py`:

```python
history = []


def ask(question, fail=False):
    history.append({"role": "user", "content": question})  # ghi trước khi gọi API
    if fail:
        raise ConnectionError("mất mạng")
    history.append({"role": "assistant", "content": "..."})


ask("Mấy giờ mở cửa?")
try:
    ask("Đổi hàng được không?", fail=True)
except ConnectionError:
    pass
ask("Đổi hàng được không?")
print([message["role"] for message in history])
```

```
['user', 'assistant', 'user', 'user', 'assistant']
```

Sau một lỗi mạng, lịch sử còn câu hỏi mồ côi, lần hỏi lại thành hai tin `user` liền nhau. Sửa: ghi khi đã có câu trả lời.

**Không bắt lỗi hết ngân sách.**

`broken_budget.py`:

```python
import sys

import anthropic

from bot import Chatbot
from fake_claude import FakeClaude

sys.tracebacklimit = 0

with FakeClaude(["x"]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    Chatbot(client, budget_usd=0.001).ask("Chào")
```

```
bot.BudgetExceeded: đã dùng 0.0000 USD, câu này có thể tốn thêm 0.0052 USD
```

Đúng ra chương trình phải báo cho người dùng như `cli.py`, không phải đổ traceback. Số "đã dùng 0.0000" cho thấy trần thấp hơn cả một lượt.

# Tóm tắt

- Lớp chatbot giữ logic, CLI giữ màn hình.
- Kiểm tra ngân sách bằng chi phí xấu nhất, trước khi gọi.
- Chỉ ghi lịch sử khi câu trả lời đã xong.
- Bộ ca gồm cả câu hỏi ngoài phạm vi; đọc từng ca trượt.

Bài tiếp theo: `022-embeddings`, bắt đầu cho chatbot tra cứu tài liệu.
