---
title: "Mẫu thiết kế agent: chọn cái đơn giản nhất đủ dùng"
track: llm/core
level: L3
prereqs:
  - tracks/llm/core/L3-senior/034-context-engineering
status: verified
scene3d: null
sources:
  - https://www.anthropic.com/engineering/building-effective-agents  # workflow và agent, năm mẫu, nguyên tắc đơn giản (đọc 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt workflow (đường đi do code định) với agent (đường đi do mô hình chọn).
2. Viết chaining, routing, chạy song song và điều phối bằng code thuần.
3. Ước lượng cái giá của mỗi mẫu bằng số lượt gọi.
4. Chọn mẫu đơn giản nhất đủ cho một việc.

# Giải thích

Bài `029-agent-loop` viết vòng lặp để mô hình tự quyết bước tiếp theo, và `034-context-engineering` giữ context của vòng đó gọn. Nhưng nhiều việc không cần mô hình quyết gì cả: các bước đã biết trước, chỉ cần gọi mô hình vài lần theo đúng thứ tự.

## Năm mẫu workflow và agent

| Mẫu | Đường đi | Dùng khi |
|---|---|---|
| **Chaining** | Bước A, kiểm tra, bước B | Việc tách được thành bước cố định |
| **Routing** | Phân loại, rồi chọn một nhánh | Có vài loại đầu vào cần cách làm khác nhau |
| **Song song** | Chia phần, hoặc bỏ phiếu | Các phần độc lập, hoặc cần chắc hơn |
| **Orchestrator-workers** | Một mô hình chia việc, nhiều worker làm | Không biết trước có những việc con nào |
| **Evaluator-optimizer** | Viết, chấm, sửa, lặp | Tiêu chí rõ và góp ý thật sự làm bản tốt hơn |
| **Agent** | Mô hình tự chọn từng bước | Không định trước được đường đi |

**Nhiều agent** là khi các worker trong mẫu điều phối tự là agent, mỗi cái có context và công cụ riêng. Nó đắt nhất và khó gỡ lỗi nhất.

Nguyên tắc: bắt đầu bằng **một lượt gọi**. Chỉ thêm độ phức tạp khi bộ đánh giá cho thấy cần. Mỗi lượt thêm là thêm tiền, độ trễ, và một chỗ có thể sai.

## Số trong bài từ đâu

Mọi câu trả lời đến từ server giả `fake_claude.py`, nên bài cho thấy **luồng điều khiển** và số lượt gọi, không cho biết mẫu nào trả lời hay hơn. Muốn biết thì dùng bộ đánh giá như `020-first-eval`. Cài: `pip install -r requirements.txt`.

# Ví dụ

## Ví dụ mẫu (I Do): năm cách đi

`llm.py` gói một lượt gọi:

```python
import anthropic

from fake_claude import FakeClaude

MODEL = "claude-haiku-5-5"


def ask(client: anthropic.Anthropic, system: str, text: str) -> str:
    response = client.messages.create(model=MODEL, max_tokens=500, system=system,
                                      messages=[{"role": "user", "content": text}])
    return "".join(b.text for b in response.content if b.type == "text").strip()


def by_system(answers: dict):
    """Câu trả lời giả chọn theo system prompt, để gọi song song vẫn ra đúng chỗ."""
    return lambda body: answers[body["system"]]


def client_for(fake: FakeClaude) -> anthropic.Anthropic:
    return anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
```

`patterns.py`:

```python
import json
from concurrent.futures import ThreadPoolExecutor

from llm import ask


def chain(client, order_note: str) -> str | None:
    """Hai bước nối tiếp, có cổng kiểm tra bằng code ở giữa."""
    draft = ask(client, "Viết thư xin lỗi khách, có mã đơn.", order_note)
    if "DH-" not in draft:  # cổng: không đạt thì dừng, khỏi tốn bước sau
        return None
    return ask(client, "Rút thư còn tối đa hai câu, giữ mã đơn.", draft)


ROUTES = {"shipping": "Bạn lo việc giao hàng.", "return": "Bạn lo việc đổi trả."}


def route(client, message: str) -> str:
    """Phân loại rồi chuyển tới prompt chuyên; nhãn lạ thì chuyển người."""
    label = ask(client, "Trả lời một nhãn: shipping, return, other.", message).lower()
    if label not in ROUTES:
        return "chuyển nhân viên"
    return ask(client, ROUTES[label], message)


CHECKS = {
    "privacy": "Câu trả lời có lộ số điện thoại hay địa chỉ không? yes hoặc no.",
    "promise": "Câu trả lời có hứa hoàn tiền không? yes hoặc no.",
}


def parallel_checks(client, reply: str) -> list[str]:
    """Chia phần: mỗi lượt soi một lỗi, chạy cùng lúc."""
    with ThreadPoolExecutor() as pool:
        futures = {name: pool.submit(ask, client, system, reply) for name, system in CHECKS.items()}
    return [name for name, future in futures.items() if future.result().lower() != "no"]


def vote(client, question: str, times: int = 3) -> bool:
    """Bỏ phiếu: cùng một câu hỏi nhiều lần, đa số thắng."""
    with ThreadPoolExecutor() as pool:
        answers = list(pool.map(lambda _: ask(client, "Tin này có phải lừa đảo? yes hoặc no.", question), range(times)))
    return sum(a.lower() == "yes" for a in answers) * 2 > times


def orchestrate(client, task: str, max_workers: int = 4) -> str:
    """Điều phối: mô hình chia việc lúc chạy, không biết trước có mấy việc."""
    plan = ask(client, "Chia việc thành danh sách JSON các chuỗi.", task)
    subtasks = json.loads(plan)[:max_workers]  # trần cứng do code giữ
    with ThreadPoolExecutor() as pool:
        results = list(pool.map(lambda sub: ask(client, "Làm đúng một việc được giao.", sub), subtasks))
    return ask(client, "Gộp các kết quả thành một câu trả lời.", "\n".join(results))
```

`demo.py`:

```python
from fake_claude import FakeClaude
from llm import by_system, client_for
from patterns import CHECKS, chain, orchestrate, parallel_checks, route, vote


def show(name: str, replies: list, run) -> None:
    with FakeClaude(replies) as fake:
        result = run(client_for(fake))
    print(f"{name:14} {len(fake.requests)} lượt gọi -> {result!r}")


show("chaining", ["Xin lỗi quý khách về đơn DH-7.", "Xin lỗi vì đơn DH-7 trễ."],
     lambda c: chain(c, "Đơn DH-7 trễ"))
show("cổng chặn", ["Xin lỗi quý khách."], lambda c: chain(c, "Đơn trễ"))
show("routing", ["return", "Mình hướng dẫn bạn đổi hàng."], lambda c: route(c, "Áo chật quá"))
checks = by_system({CHECKS["privacy"]: "no", CHECKS["promise"]: "yes"})
show("sectioning", [checks] * 2, lambda c: parallel_checks(c, "Shop sẽ hoàn tiền cho bạn."))
show("voting", ["yes", "no", "yes"], lambda c: vote(c, "Chuyển khoản trước để nhận quà"))
plan = by_system({"Chia việc thành danh sách JSON các chuỗi.": '["giá", "tồn kho", "phí ship"]',
                  "Làm đúng một việc được giao.": "xong một việc",
                  "Gộp các kết quả thành một câu trả lời.": "Còn hàng, 99k, ship 20k."})
show("orchestrator", [plan] * 5, lambda c: orchestrate(c, "Báo giá máy xay"))
```

```
chaining       2 lượt gọi -> 'Xin lỗi vì đơn DH-7 trễ.'
cổng chặn      1 lượt gọi -> None
routing        2 lượt gọi -> 'Mình hướng dẫn bạn đổi hàng.'
sectioning     2 lượt gọi -> ['promise']
voting         3 lượt gọi -> True
orchestrator   5 lượt gọi -> 'Còn hàng, 99k, ship 20k.'
```

Từng quyết định:

- **Cổng** trong `chain` là code thường. Kiểm được bằng code thì đừng hỏi mô hình.
- `route` không tin nhãn lạ. Lối ra là người, không phải đoán tiếp.
- `parallel_checks` coi mọi thứ khác `no` là có vấn đề: nghi thì chặn.
- `orchestrate` cắt kế hoạch ở `max_workers`. Mô hình đề xuất, code giữ trần.
- Orchestrator tốn 5 lượt cho một câu trả lời; một lượt gọi có thể đã đủ cho việc báo giá này. Đó là lý do chọn mẫu theo nhu cầu.

## Cùng làm (We Do): bỏ phiếu

```python
def majority(answers: list[str], expected: str = "yes") -> bool:
    return sum(a.strip().lower() == ____ for a in answers) * ____ > len(____)
```

Gợi ý: "quá nửa", không phải "ít nhất nửa".

Đáp án: `expected`, `2`, `answers`.

## Tự làm (You Do)

1. `route_by_rules(message)`: phân loại bằng từ khóa, không gọi mô hình.
2. `majority(answers, expected)`: quá nửa phiếu.
3. `evaluate_and_improve(client, task, max_rounds)`: viết, chấm, sửa; trả bản cuối và số vòng chấm.
4. `cheapest_pattern(steps_known, needs_specialists, independent_parts)`: chọn mẫu.

Lời giải:

`answers.py`:

```python
"""Lời giải phần Tự làm."""
from llm import ask


def route_by_rules(message: str) -> str:
    """Routing không cần mô hình: rẻ và đoán trước được."""
    text = message.lower()
    if "đổi" in text or "trả" in text:
        return "return"
    if "giao" in text or "ship" in text:
        return "shipping"
    return "other"


def majority(answers: list[str], expected: str = "yes") -> bool:
    return sum(a.strip().lower() == expected for a in answers) * 2 > len(answers)


def evaluate_and_improve(client, task: str, max_rounds: int = 3) -> tuple[str, int]:
    """Một lượt viết, một lượt chấm; dừng khi người chấm trả 'ok' hoặc hết vòng."""
    draft = ask(client, "Viết bản nháp.", task)
    for round_number in range(1, max_rounds + 1):
        feedback = ask(client, "Chấm bản nháp: trả 'ok' hoặc nêu chỗ cần sửa.", draft)
        if feedback.lower() == "ok":
            return draft, round_number
        draft = ask(client, "Sửa bản nháp theo góp ý.", f"{draft}\n<feedback>{feedback}</feedback>")
    return draft, max_rounds


def cheapest_pattern(steps_known: bool, needs_specialists: bool, independent_parts: bool) -> str:
    if not steps_known:
        return "agent"
    if needs_specialists:
        return "routing"
    if independent_parts:
        return "parallel"
    return "chaining"
```

Kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Số phiếu chẵn.**

`misconception_vote_even.py`:

```python
answers = ["yes", "yes", "no", "no"]
yes = answers.count("yes")
print("yes:", yes, "no:", answers.count("no"))
print("yes >= nửa số phiếu:", yes >= len(answers) / 2)
```

```
yes: 2 no: 2
yes >= nửa số phiếu: True
```

Hòa mà vẫn tính là "yes". Sửa: số phiếu lẻ, và đòi quá nửa.

**Thêm bước mà không tính tiền.**

`misconception_cost.py`:

```python
# Mỗi lượt giả định 800 token vào, 200 token ra, giá claude-sonnet-5-6 (2 và 10 USD/1 triệu)
one_call = (800 * 2 + 200 * 10) / 1_000_000
for name, calls in [("một lượt", 1), ("chaining 2 bước", 2), ("voting 3 phiếu", 3), ("orchestrator 4 worker", 6)]:
    print(f"{name:22} {calls} lượt  {calls * one_call * 100_000:7,.0f} USD / 100.000 yêu cầu")
```

```
một lượt               1 lượt      360 USD / 100.000 yêu cầu
chaining 2 bước        2 lượt      720 USD / 100.000 yêu cầu
voting 3 phiếu         3 lượt    1,080 USD / 100.000 yêu cầu
orchestrator 4 worker  6 lượt    2,160 USD / 100.000 yêu cầu
```

Số token mỗi lượt là giả định, nhưng tỉ lệ thì rõ: sáu lượt là sáu lần tiền. Sửa: đo chất lượng tăng bao nhiêu trước khi trả giá đó.

**Tin kế hoạch của mô hình là JSON.**

`broken_plan.py`:

```python
import sys

from fake_claude import FakeClaude
from llm import client_for
from patterns import orchestrate

sys.tracebacklimit = 0

with FakeClaude(["Đây là kế hoạch: 1) xem giá 2) xem kho"]) as fake:
    orchestrate(client_for(fake), "Báo giá")
```

```
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

Sửa: dùng structured outputs (bài `017-structured-output`) cho bước lập kế hoạch, và xử lý khi vẫn sai.

# Tóm tắt

- Workflow khi biết trước các bước; agent khi không.
- Chaining có cổng, routing có lối ra cho nhãn lạ, song song để độc lập hoặc bỏ phiếu.
- Orchestrator chia việc lúc chạy; code vẫn giữ trần.
- Mỗi lượt thêm phải đáng tiền trên bộ đánh giá.

Bài tiếp theo: `036-agent-evals`, đo cả kết quả lẫn đường đi của agent.
