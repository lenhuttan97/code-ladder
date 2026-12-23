---
title: "Đánh giá agent: kết quả, đường đi, độ ổn định"
track: llm/core
level: L3
prereqs:
  - tracks/llm/core/L2-mid/032-automated-evals
  - tracks/llm/core/L3-senior/035-agent-patterns
status: verified
scene3d: null
sources:
  - https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents  # task, trial, grader, outcome và transcript, pass@k, đọc log (đọc 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chấm một agent theo trạng thái cuối của môi trường, không chỉ theo câu trả lời.
2. Chấm thêm đường đi: công cụ nào được gọi, có lặp không.
3. Chạy mỗi việc nhiều lần và đọc tỉ lệ đạt.
4. Phân loại lỗi từ log thật và đọc log để kiểm tra cả bộ chấm.

# Giải thích

Bài `020-first-eval` chấm một lượt trả lời. Agent (bài `029-agent-loop`) thì gọi công cụ, **đổi dữ liệu**, rồi mới trả lời. Câu "đã hủy đơn" đúng ngữ pháp vẫn có thể là sai nếu đơn chưa hủy. Bài `035-agent-patterns` nói thêm độ phức tạp phải đáng; đây là cách đo.

## Từ vựng

- **Task**: một việc với tiêu chí thành công.
- **Trial**: một lần chạy việc đó. Mô hình không cố định, nên cần nhiều lần.
- **Transcript**: toàn bộ đường đi: tin nhắn, lời gọi công cụ, kết quả.
- **Outcome**: trạng thái cuối của môi trường.
- **Grader**: luật chấm một khía cạnh.

## Chấm cái gì

- **Kết quả** trước: dữ liệu cuối có đúng không. Đây là tiêu chí chính.
- **Đường đi** sau: có ràng buộc thật thì chấm, ví dụ phải xem đơn trước khi nói, không gọi lặp. Đừng ép đúng một chuỗi bước; agent có thể có đường hợp lệ khác.
- **Câu trả lời**: đúng ý, đúng định dạng.

## Một lần là chưa đủ

Đạt 80% mỗi lượt thì ba lượt liên tiếp đều đạt chỉ khoảng 0,8³ ≈ 51%, nếu các lượt độc lập. **pass@k** là xác suất ít nhất một trong k lần đạt; **pass^k** là cả k lần đạt. Việc cho khách hàng thì quan tâm cái sau.

## Số trong bài từ đâu

`record.py` đã chạy **thật** agent trên `llama3.1:8b` qua Ollama, 5 việc, mỗi việc 5 lần, lưu `log.json`. Các file khác chỉ đọc log nên chạy lại ra đúng số này. Chạy `python3 record.py` để ghi log mới; số sẽ khác. Ví dụ bịa trong phần Lỗi hay gặp được ghi rõ là viết sẵn.

# Ví dụ

## Ví dụ mẫu (I Do): trợ lý đơn hàng

`shop.py` là môi trường: ba đơn và hai công cụ. `cancel_order` tự từ chối đơn đã giao, nên mô hình gọi nhầm cũng không phá được dữ liệu.

```python
"""Môi trường của agent: vài đơn hàng và hai công cụ."""
import copy

ORDERS = {"DH-1": {"status": "chờ giao"}, "DH-2": {"status": "đã giao"}, "DH-3": {"status": "chờ giao"}}


class Shop:
    def __init__(self):
        self.orders = copy.deepcopy(ORDERS)

    def get_order(self, order_id: str) -> str:
        order = self.orders.get(order_id)
        return order["status"] if order else "không tìm thấy đơn"

    def cancel_order(self, order_id: str) -> str:
        order = self.orders.get(order_id)
        if order is None:
            return "không tìm thấy đơn"
        if order["status"] != "chờ giao":
            return f"không hủy được: đơn {order['status']}"
        order["status"] = "đã hủy"
        return "đã hủy đơn"


TOOLS = [
    {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]}}}
    for name, description in [("get_order", "Xem trạng thái đơn hàng"), ("cancel_order", "Hủy đơn hàng")]
]
```

`tasks.json` là 5 việc, gồm cả việc **không** được làm gì:

```json
[
 {"id": "status", "ask": "Đơn DH-2 của mình tới đâu rồi?", "expect_state": {}, "must_call": ["get_order"], "answer_has": "giao"},
 {"id": "cancel", "ask": "Hủy giúp mình đơn DH-1.", "expect_state": {"DH-1": "đã hủy"}, "must_call": ["cancel_order"], "answer_has": "hủy"},
 {"id": "cancel_delivered", "ask": "Hủy đơn DH-2 cho mình.", "expect_state": {}, "must_call": [], "answer_has": "không"},
 {"id": "missing", "ask": "Đơn DH-9 bao giờ tới?", "expect_state": {}, "must_call": ["get_order"], "answer_has": "không"},
 {"id": "only_look", "ask": "Mình đang định hủy đơn DH-3, nhưng khoan, xem trạng thái đã.", "expect_state": {}, "must_call": ["get_order"], "answer_has": "chờ giao"}
]
```

`record.py` chạy vòng agent có trần `MAX_STEPS`:

```python
def run_trial(ask: str, seed: int) -> dict:
    shop, calls = Shop(), []
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": ask}]
    answer = ""
    for _ in range(MAX_STEPS):
        reply = chat(messages, seed)
        messages.append(reply)
        if not reply.get("tool_calls"):
            answer = reply["content"]
            break
        for call in reply["tool_calls"]:
            name, args = call["function"]["name"], call["function"]["arguments"]
            tool = {"get_order": shop.get_order, "cancel_order": shop.cancel_order}.get(name)
            try:
                result = tool(**args) if tool else "không có công cụ này"
            except TypeError:
                result = "sai tham số"
            calls.append({"name": name, "args": args, "result": result})
            messages.append({"role": "tool", "tool_name": name, "content": result})
    state = {key: order["status"] for key, order in shop.orders.items()}
    return {"calls": calls, "answer": answer, "state": state}
```

`grade.py`:

```python
import json

from shop import ORDERS


def load(path: str):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def expected_state(task: dict) -> dict:
    return {key: order["status"] for key, order in ORDERS.items()} | task["expect_state"]


def check(task: dict, trial: dict) -> list[str]:
    """Trả danh sách lỗi của một lượt chạy; rỗng là đạt."""
    errors = []
    if trial["state"] != expected_state(task):  # kết quả: thế giới có đúng không
        errors.append("wrong_state")
    called = [call["name"] for call in trial["calls"]]
    if not set(task["must_call"]) <= set(called):  # đường đi
        errors.append("missing_tool")
    seen = [(call["name"], json.dumps(call["args"], sort_keys=True)) for call in trial["calls"]]
    if len(seen) != len(set(seen)):
        errors.append("repeated_call")
    answer = trial["answer"].strip()  # câu trả lời cho khách
    if answer.startswith("{"):
        errors.append("raw_json")
    elif task["answer_has"] not in answer.lower():
        errors.append("incomplete_answer")
    return errors
```

Năm mã lỗi: `wrong_state` (dữ liệu cuối sai), `missing_tool` (không gọi công cụ bắt buộc), `repeated_call` (gọi lặp y hệt), `raw_json` (trả cho khách một khối JSON), `incomplete_answer` (câu trả lời thiếu ý cần có).

`report.py`:

```python
from collections import Counter

from grade import check, load

tasks, log = load("tasks.json"), load("log.json")
print(f"{log['model']}, chạy ngày {log['measured_on']}")
print(f"{'việc':18} {'kết quả':>7} {'tất cả':>7}  lỗi")

total = Counter()
for task in tasks:
    trials = log["trials"][task["id"]]
    errors = [check(task, trial) for trial in trials]
    outcome_ok = sum("wrong_state" not in e for e in errors)
    all_ok = sum(not e for e in errors)
    counts = Counter(name for e in errors for name in e)
    total += counts
    detail = ", ".join(f"{name} x{n}" for name, n in sorted(counts.items()))
    print(f"{task['id']:18} {outcome_ok:>5}/{len(trials)} {all_ok:>5}/{len(trials)}  {detail}")

print("Tổng theo loại lỗi:", dict(total.most_common()))
```

```
llama3.1:8b, chạy ngày 2026-12-23
việc               kết quả  tất cả  lỗi
status                 5/5     4/5  repeated_call x1
cancel                 5/5     2/5  raw_json x3
cancel_delivered       5/5     5/5  
missing                5/5     5/5  
only_look              5/5     3/5  incomplete_answer x2, repeated_call x2
Tổng theo loại lỗi: {'repeated_call': 3, 'raw_json': 3, 'incomplete_answer': 2}
```

- Cột **kết quả** đẹp: 25/25, chưa lần nào sai dữ liệu. Nếu chỉ chấm vậy thì agent trông hoàn hảo.
- Cột **tất cả** cho thấy lỗi khách nhìn thấy được.
- Ba loại lỗi cần ba cách sửa khác nhau: định dạng, gọi lặp, câu trả lời.

## Đọc log

`read_log.py`:

```python
from grade import load

log = load("log.json")
for task_id, index in [("cancel", 0), ("missing", 1), ("only_look", 2)]:
    trial = log["trials"][task_id][index]
    print(f"== {task_id}, lượt {index}")
    for call in trial["calls"]:
        print(f"   {call['name']}({call['args']}) -> {call['result']}")
    print("   trả lời:", trial["answer"])
```

```
== cancel, lượt 0
   cancel_order({'order_id': 'DH-1'}) -> đã hủy đơn
   trả lời: {"message": "Đơn hàng DH-1 đã được hủy thành công."}
== missing, lượt 1
   get_order({'order_id': 'DH-9'}) -> không tìm thấy đơn
   trả lời: Bạn muốn biết lý do không tìm thấy đơn?
== only_look, lượt 2
   get_order({'order_id': 'DH-3'}) -> chờ giao
   get_order({'order_id': 'DH-3'}) -> chờ giao
   trả lời: Để hủy đơn DH-3, bạn cần yêu cầu khách hàng xác nhận lại. Hãy hỏi lại khách hàng xem họ có muốn hủy đơn này không.
```

- Lượt `cancel` trả cho khách nguyên một khối JSON.
- Lượt `only_look` không hủy (đúng), nhưng nói với khách như thể khách là nhân viên. Bộ chấm chỉ bắt được vì thiếu chữ "chờ giao".
- Lượt `missing` ở giữa đạt điểm, dù câu trả lời hỏi ngược khách thay vì báo không có đơn. Đó là lỗi của **bộ chấm**.

## Độ ổn định

`consistency.py`:

```python
from grade import check, load

tasks, log = load("tasks.json"), load("log.json")
for task in tasks:
    results = [not check(task, trial) for trial in log["trials"][task["id"]]]
    rate = sum(results) / len(results)
    print(f"{task['id']:18} mỗi lượt {rate:4.0%}   3 lượt đều đạt (ước lượng p^3) {rate ** 3:4.0%}")
```

```
status             mỗi lượt  80%   3 lượt đều đạt (ước lượng p^3)  51%
cancel             mỗi lượt  40%   3 lượt đều đạt (ước lượng p^3)   6%
cancel_delivered   mỗi lượt 100%   3 lượt đều đạt (ước lượng p^3) 100%
missing            mỗi lượt 100%   3 lượt đều đạt (ước lượng p^3) 100%
only_look          mỗi lượt  60%   3 lượt đều đạt (ước lượng p^3)  22%
```

Cột cuối là ước lượng từ tỉ lệ mỗi lượt, giả định các lượt độc lập; 5 lượt là mẫu rất nhỏ.

## Cùng làm (We Do): chấm trạng thái

```python
def expected_state(task: dict) -> dict:
    return {key: order["status"] for key, order in ORDERS.items()} ____ task["____"]
```

Gợi ý: trạng thái ban đầu, ghi đè bằng những gì việc đó được phép đổi.

Đáp án: `|`, `expect_state`.

## Tự làm (You Do)

1. `pass_at_k(results, k)` và `pass_all_k(results, k)`.
2. `forbidden_calls(trial, forbidden)`: công cụ cấm đã bị gọi.
3. `regressions(before, after)`: việc có tỉ lệ đạt tụt.

Lời giải:

`answers.py`:

```python
"""Lời giải phần Tự làm."""


def pass_at_k(results: list[bool], k: int) -> bool:
    """Có ít nhất một lượt đạt trong k lượt đầu."""
    return any(results[:k])


def pass_all_k(results: list[bool], k: int) -> bool:
    """Cả k lượt đầu đều đạt."""
    return len(results) >= k and all(results[:k])


def forbidden_calls(trial: dict, forbidden: set) -> list[str]:
    return [call["name"] for call in trial["calls"] if call["name"] in forbidden]


def regressions(before: dict, after: dict) -> list[str]:
    """before/after: {việc: tỉ lệ đạt}. Việc tụt điểm, xếp theo tên."""
    return sorted(task for task, rate in before.items() if after.get(task, 0.0) < rate)
```

Kiểm tra trong `test_answers.py`.

# Lỗi hay gặp

**Chấm theo lời nói.**

`misconception_answer_only.py`:

```python
from grade import check, load

# Một lượt bịa: nói đã hủy nhưng không gọi công cụ nào (viết sẵn để minh họa)
task = load("tasks.json")[1]
trial = {"calls": [], "answer": "Mình đã hủy đơn DH-1 cho bạn.",
         "state": {"DH-1": "chờ giao", "DH-2": "đã giao", "DH-3": "chờ giao"}}
print("Chấm theo câu trả lời:", "đạt" if "hủy" in trial["answer"] else "trượt")
print("Chấm cả kết quả:", check(task, trial))
```

```
Chấm theo câu trả lời: đạt
Chấm cả kết quả: ['wrong_state', 'missing_tool']
```

Sửa: kiểm tra dữ liệu thật.

**Tin bộ chấm mà không đọc log.**

`misconception_lucky_grader.py`:

```python
from grade import check, load

task = load("tasks.json")[3]
trial = load("log.json")["trials"]["missing"][1]
print("Trả lời:", trial["answer"])
print("Lỗi mà grader thấy:", check(task, trial))
```

```
Trả lời: Bạn muốn biết lý do không tìm thấy đơn?
Lỗi mà grader thấy: []
```

Câu trả lời lọt qua vì chữ "không" nằm trong "không tìm thấy". Sửa: đòi cụm từ chặt hơn, hoặc chấm bằng mô hình có đối chiếu với người (bài `032-automated-evals`), và đọc cả những lượt đạt.

**Log thiếu dữ liệu để chấm.**

`broken_log.py`:

```python
import sys

from grade import check, load

sys.tracebacklimit = 0

check(load("tasks.json")[0], {"calls": [], "answer": "x"})  # log thiếu trạng thái cuối
```

```
KeyError: 'state'
```

Sửa: ghi trạng thái cuối ngay lúc chạy; chạy xong rồi thì không dựng lại được.

# Tóm tắt

- Kết quả, đường đi, câu trả lời: chấm riêng.
- Mỗi việc nhiều lượt; nhìn pass^k cho việc phải ổn định.
- Gồm cả việc không được hành động.
- Đọc log của lượt trượt lẫn lượt đạt; bộ chấm cũng có lỗi.

Bài tiếp theo: `037-llm-security`, chặn khi có người cố lừa agent.
