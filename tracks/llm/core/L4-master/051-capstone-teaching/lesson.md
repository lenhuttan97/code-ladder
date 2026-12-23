---
title: "Dạy lại: giải thích một agent cho người mới"
track: llm/core
level: L4
prereqs:
  - tracks/llm/core/L4-master/044-transformer-from-scratch
  - tracks/llm/core/L4-master/050-llm-architecture-tradeoffs
status: verified
scene3d: null
sources:
  - https://www.anthropic.com/engineering/building-effective-agents  # agent dùng công cụ trong vòng lặp, lấy kết quả từ môi trường, cần điều kiện dừng
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn **một** ý để dạy và viết mục tiêu quan sát được.
2. Dựng một ví dụ nhỏ mà người mới đoán được từng bước.
3. Dùng câu hỏi dự đoán để phát hiện hiểu sai.
4. Sửa bài giảng dựa trên câu trả lời của người học thật.

# Giải thích

Bạn đã đi từ gọi API (013) tới attention (044) và chọn kiến trúc (050). Dạy lại là phép thử cuối: chỗ nào bạn không giải thích được bằng ví dụ nhỏ, chỗ đó bạn chưa chắc.

## 1. Chọn hẹp

"Dạy về agent" quá rộng. "Ai chạy công cụ trong vòng lặp agent" dạy được trong 15 phút. Mục tiêu nên là việc người học **làm** được: vẽ, đoán, sửa, không phải "hiểu".

## 2. Ví dụ đoán được

Mô hình thật trả lời khác nhau mỗi lần và cần khóa API. Với bài đầu tiên, hãy thay nó bằng vài luật cố định, và **nói rõ đó là giả**. Người học tập trung vào vòng lặp, là thứ bạn đang dạy.

## 3. Hỏi trước khi cho xem

Dừng trước mỗi bước và hỏi "bạn nghĩ chuyện gì xảy ra tiếp?". Câu đoán sai cho bạn biết người học đang tin gì.

## 4. Đo, rồi sửa

Sau bài, cho một câu áp dụng mới. Câu nhiều người sai là chỗ bài giảng cần sửa, không phải lỗi của người học.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (chỉ cần Python).

## Ví dụ mẫu (I Do): bài giảng 15 phút về agent

Đối tượng: biết Python cơ bản. Ý duy nhất: **mô hình chỉ đề nghị, chương trình mới làm**.

Mở đầu bằng tình huống: khách hỏi shop còn vở không. Mô hình không biết kho. Nó chỉ có thể **xin** chương trình tra giúp.

`agent.py`:

```python
# module: the smallest agent worth showing to a beginner
STOCK = {"bút": 12, "vở": 0}


def check_stock(item):
    return STOCK.get(item, "không có mặt hàng này")


TOOLS = {"check_stock": check_stock}


def scripted_model(history):
    """A stand-in for the model: fixed rules, so the class can predict every step."""
    looked_up = {entry["item"]: entry["result"] for entry in history if entry["role"] == "tool"}
    if "vở" not in looked_up:
        return {"tool": "check_stock", "item": "vở"}
    if looked_up["vở"] == 0 and "bút" not in looked_up:
        return {"tool": "check_stock", "item": "bút"}
    return {"answer": f"Vở đã hết, bút còn {looked_up['bút']} cái."}


def run(model, question, max_steps=5, show=print):
    history = [{"role": "user", "text": question}]
    for step in range(1, max_steps + 1):
        decision = model(history)
        if "answer" in decision:
            show(f"{step}. model answers: {decision['answer']}")
            return decision["answer"]
        result = TOOLS[decision["tool"]](decision["item"])
        show(f"{step}. model asks {decision['tool']}({decision['item']!r}), program returns {result!r}")
        history.append({"role": "tool", "item": decision["item"], "result": result})
    show("stopped: too many steps")
    return None
```

`scripted_model` đứng thế mô hình thật. Trước khi chạy, hỏi người học: vở có 0 cái, bước tiếp theo sẽ là gì?

`demo_agent.py`:

```python
from agent import run, scripted_model

run(scripted_model, "Shop còn vở không?")
```

```
1. model asks check_stock('vở'), program returns 0
2. model asks check_stock('bút'), program returns 12
3. model answers: Vở đã hết, bút còn 12 cái.
```

Chỉ vào từng dòng và hỏi "ai làm việc này?". Mô hình chọn công cụ và viết câu trả lời; hàm `check_stock` chạy trong chương trình của bạn.

Ý thứ hai, chỉ nói khi ý đầu đã chắc: vòng lặp cần giới hạn.

`demo_limit.py`:

```python
from agent import run


def stubborn_model(history):
    return {"tool": "check_stock", "item": "vở"}


run(stubborn_model, "Shop còn vở không?", max_steps=3)
```

```
1. model asks check_stock('vở'), program returns 0
2. model asks check_stock('vở'), program returns 0
3. model asks check_stock('vở'), program returns 0
stopped: too many steps
```

Kế hoạch của buổi học viết ra trước, rồi soát:

`plan.py`:

```python
# module: check a teaching plan before using it on a real learner
PLAN = {
    "audience": "người biết Python cơ bản, chưa gọi API mô hình nào",
    "goal": "vẽ lại vòng lặp agent và chỉ ra ai là người chạy công cụ",
    "new_terms": ["công cụ", "vòng lặp", "giới hạn bước"],
    "prediction": "Sau khi biết vở hết, bạn nghĩ mô hình sẽ làm gì?",
    "learner_does": "thêm mặt hàng thước vào STOCK rồi đoán các bước trước khi chạy",
    "check": "Nếu mô hình đòi xóa file, chương trình của bạn làm gì?",
}
REQUIRED = ["audience", "goal", "new_terms", "prediction", "learner_does", "check"]
VAGUE = ["hiểu", "nắm được", "biết về"]


def review(plan):
    """Problems a reader can fix before the lesson."""
    found = [f"missing {key}" for key in REQUIRED if not plan.get(key)]
    if any(word in plan.get("goal", "") for word in VAGUE):
        found.append("goal cannot be observed")
    if len(plan.get("new_terms", [])) > 4:
        found.append("more than 4 new terms")
    return found
```

`demo_plan.py`:

```python
from plan import PLAN, review

print("the plan in this lesson:", review(PLAN) or "no problems found")
draft = {"goal": "hiểu agent", "new_terms": ["agent", "tool", "loop", "context", "token", "MCP"]}
for problem in review(draft):
    print(" -", problem)
```

```
the plan in this lesson: no problems found
 - missing audience
 - missing prediction
 - missing learner_does
 - missing check
 - goal cannot be observed
 - more than 4 new terms
```

Bản nháp bị bắt vì mục tiêu "hiểu agent" không quan sát được, thiếu phần người học làm, và nhồi sáu thuật ngữ.

## Cùng làm (We Do): viết lại mục tiêu

Sửa ba mục tiêu này thành việc quan sát được:

```text
"Hiểu RAG"           → "____ hai bước của RAG và chỉ ra bước nào sai khi câu trả lời thiếu căn cứ"
"Nắm được token"     → "____ số token của một câu, rồi kiểm bằng API đếm token"
"Biết về attention"  → "____ trọng số của ba token với số cho sẵn"
```

Gợi ý: bắt đầu bằng một động từ người khác nhìn thấy được.

Đáp án có thể là: `vẽ`, `ước lượng`, `tính`.

## Tự làm (You Do)

1. `run_safely(decision, allowed)`: chỉ chạy công cụ trong danh sách cho phép. Dùng nó để dạy vì sao không chạy bất cứ gì mô hình xin.
2. `tools_used(history)`: danh sách mặt hàng đã tra, để so với dự đoán của người học.
3. `score_answers(expected, given)`: tỷ lệ đúng và câu cần dạy lại.
4. Capstone: chọn transformer, RAG hoặc agent. Viết `PLAN` và ví dụ chạy được, dạy cho **một người thật**, ghi lại câu họ đoán sai, sửa bài một lần.

Lời giải bài 1 đến 3 (`solutions.py`, được test trong `test_teaching.py`):

```python
# module: solutions for the exercises
from agent import TOOLS


def run_safely(decision, allowed=frozenset({"check_stock"})):
    """Run a tool call from a model, refusing anything not on the list."""
    name = decision.get("tool")
    if name not in allowed or name not in TOOLS:
        return f"error: unknown tool {name!r}"
    return TOOLS[name](decision["item"])


def tools_used(history):
    """The items looked up, in order. Useful for asking a learner to predict them."""
    return [entry["item"] for entry in history if entry["role"] == "tool"]


def score_answers(expected, given):
    """Share of prediction questions a learner got right, and the ones to teach again."""
    missed = [question for question, answer in expected.items() if given.get(question) != answer]
    return 1 - len(missed) / len(expected), missed
```

Bài 4 tự chấm theo bảng này:

| Câu hỏi | Đạt khi |
|---|---|
| Có một ý chính? | nói được trong một câu |
| Người học làm gì đó? | đoán, chạy, hoặc sửa code |
| Phần giả lập có nói rõ? | người học biết đâu không phải mô hình thật |
| Có bằng chứng học được? | làm đúng một câu áp dụng mới |

Gợi ý cho hai chủ đề còn lại: RAG thì dùng ba đoạn chính sách và tìm từ khóa (bài 050); transformer thì dùng ba token tính tay (bài 044).

# Lỗi hay gặp

`misconceptions.py`:

```python
from agent import TOOLS, run, scripted_model

print("1. 'the model runs the function'")
del TOOLS["check_stock"]
try:
    run(scripted_model, "Shop còn vở không?")
except KeyError as error:
    print("  without the program's function the loop fails: KeyError", error)

print("2. a plan can pass every check and still teach something false")
from plan import PLAN, review

wrong = {**PLAN, "goal": "giải thích rằng mô hình tự chạy công cụ"}
print("  problems found:", review(wrong))
```

```
1. 'the model runs the function'
  without the program's function the loop fails: KeyError 'check_stock'
2. a plan can pass every check and still teach something false
  problems found: []
```

1. **"Mô hình tự chạy hàm".** Bỏ hàm khỏi chương trình thì vòng lặp hỏng: mô hình chỉ đưa ra tên và tham số.
2. **Tin công cụ soát bài.** Kế hoạch dạy điều sai vẫn qua mọi kiểm tra về hình thức. Đưa nội dung cho người khác đọc và chạy lại mọi ví dụ.
3. **Dạy quá nhiều.** Sáu thuật ngữ trong 15 phút thì người học không giữ được cái nào.
4. **Để người giả thành người thật.** Không nói mô hình là giả, người học tưởng mô hình thật luôn đi đúng ba bước.
5. **Hỏi "hiểu chưa?".** Ai cũng gật. Hỏi một câu phải đoán hoặc làm.

# Tóm tắt

- Một buổi, một ý, mục tiêu quan sát được.
- Ví dụ nhỏ, đoán được, nói rõ phần giả.
- Hỏi dự đoán trước khi cho xem.
- Câu người học sai chỉ ra chỗ cần sửa bài.

Đây là bài cuối của track. Bước tiếp theo là dạy thật.
