---
title: "Đánh giá tự động: để mô hình chấm, và chấm người chấm"
track: llm/core
level: L2
prereqs:
  - tracks/llm/core/L1-junior/020-first-eval
  - tracks/llm/core/L2-mid/027-mini-project-rag-doc
status: verified
scene3d: null
sources:
  - https://platform.claude.com/docs/en/test-and-evaluate/develop-tests
  - https://docs.ollama.com/api/chat  # mô hình cục bộ dùng làm người chấm
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết lời dặn chấm có tiêu chí và đọc được phán quyết bằng code.
2. Đo độ khớp giữa bộ chấm và người: tỉ lệ khớp, kappa, hai loại lỗi.
3. Quyết định bộ chấm nào đủ tin để chạy tự động.
4. Chạy lại bộ đánh giá sau mỗi lần đổi lời dặn và xem từng ca.

# Giải thích

Bài 020 chấm bằng code: đúng khi đầu ra là một nhãn. Câu trả lời tự do thì "hai tuần" và "14 ngày" cùng đúng, so chuỗi chịu thua. Bài 027 đã gặp chuyện đó.

**LLM làm người chấm** (LLM grader): đưa câu hỏi, đáp án chuẩn và câu trả lời cho một mô hình, hỏi đạt hay không. Nhanh và rẻ hơn người, nhưng nó cũng là một mô hình, cũng sai. Trước khi tin, phải **đo nó với nhãn của người**.

Tài liệu của Anthropic về bộ đánh giá khuyên viết tiêu chí cụ thể, cho người chấm suy luận rồi mới ra phán quyết, và thử độ tin cậy trước khi dùng rộng. Họ cũng khuyên dùng mô hình chấm khác mô hình tạo ra câu trả lời.

## Ba con số

- **Tỉ lệ khớp**: bao nhiêu ca bộ chấm cho cùng nhãn với người.
- **Cohen's kappa**: phần khớp vượt quá mức may rủi. 1 là khớp hoàn toàn, 0 là không hơn đoán theo tỉ lệ nhãn, âm là tệ hơn đoán.
- **pass_sai** và **fail_sai**: cho qua câu sai, và đánh trượt câu đúng. Hai lỗi này có giá khác nhau.

# Ví dụ

## Ví dụ mẫu (I Do): 24 câu trả lời đã có nhãn

`cases.py` có 24 bộ (câu hỏi, đáp án chuẩn, câu trả lời, nhãn). Câu trả lời do người viết bài soạn: nhiều câu đúng bằng chữ khác, nhiều câu sai trông hợp lý. Nhãn được đặt **trước** khi chạy bộ chấm nào, và chỉ do một người chấm.

Ba lời dặn trong `prompts.py`:

- `vague`: "câu trả lời có tốt không".
- `rubric`: tiêu chí đạt và trượt, so với đáp án chuẩn, chỉ trả một từ.
- `steps`: liệt kê từng ý, rồi thông tin thừa, rồi mới `VERDICT:`.

Ở đây người chấm là `llama3.1:8b`; câu trả lời do người soạn, nên không có chuyện mô hình tự chấm bài mình.

```python
"""Three grader prompts. Each ends in a one-word verdict so the code can read the verdict."""

VAGUE = "Chấm xem câu trả lời có tốt không. Chỉ viết một từ: pass hoặc fail."

RUBRIC = """Bạn chấm câu trả lời của nhân viên thư viện so với đáp án chuẩn.
pass: đủ mọi ý của đáp án chuẩn (con số, điều kiện, đơn vị), dùng từ khác vẫn được.
fail: thiếu một điều kiện hoặc con số, sai, hoặc thêm thông tin không có trong đáp án chuẩn.
Lịch sự hay dài dòng không làm câu trả lời đúng hơn.
Chỉ viết một từ: pass hoặc fail."""

STEPS = """Bạn chấm câu trả lời của nhân viên thư viện so với đáp án chuẩn. Làm theo ba bước, viết ngắn:
1. Liệt kê từng ý của đáp án chuẩn và ghi câu trả lời có ý đó không. Dùng từ khác hoặc viết số bằng chữ vẫn là có.
2. Liệt kê thông tin trong câu trả lời mà đáp án chuẩn không có hoặc nói ngược lại.
3. Dòng cuối cùng viết đúng một trong hai: VERDICT: pass hoặc VERDICT: fail.
pass chỉ khi không thiếu ý nào ở bước 1 và bước 2 trống."""


def user_message(question, reference, answer):
    return f"<question>{question}</question>\n<reference>{reference}</reference>\n<answer>{answer}</answer>"
```

`record.py` đã chạy cả ba trên `llama3.1:8b` qua Ollama và lưu câu trả lời vào `grader_run.json`. Thêm một bộ chấm không dùng mô hình làm mốc:

`graders.py`:

```python
def verdict(reply):
    """"pass", "fail" or None when the reply holds no readable verdict.

    A "VERDICT:" line wins; otherwise the first word must be the verdict.
    """
    marked = re.findall(r"VERDICT:\W*(pass|fail)\b", reply, re.IGNORECASE)
    if marked:
        return marked[-1].lower()
    first = re.match(r"\W*(pass|fail)\b", reply, re.IGNORECASE)
    return first[1].lower() if first else None


def code_grader(reference, answer):
    """pass when every number written in the reference also appears in the answer."""
    numbers = re.findall(r"\d+(?:\.\d+)*", reference)
    return "pass" if all(n in answer for n in numbers) else "fail"
```

`verdict` trả `None` khi không đọc được. Đừng đoán hộ mô hình: một phản hồi lạ là một lỗi cần đếm, không phải "fail".

`graders.py`:

```python
def agreement(grader, human=HUMAN):
    return sum(g == h for g, h in zip(grader, human, strict=True)) / len(human)


def kappa(grader, human=HUMAN):
    """Cohen's kappa: agreement beyond what two raters with these label shares reach by chance."""
    observed = agreement(grader, human)
    chance = sum(grader.count(label) * human.count(label) for label in ("pass", "fail")) / len(human) ** 2
    return (observed - chance) / (1 - chance) if chance < 1 else 0.0


def confusion(grader, human=HUMAN):
    pairs = list(zip(grader, human, strict=True))
    return {
        "false_pass": sum(g == "pass" and h == "fail" for g, h in pairs),
        "false_fail": sum(g == "fail" and h == "pass" for g, h in pairs),
        "unreadable": sum(g is None for g, _ in pairs),
    }
```

`report.py`:

```python
from graders import HUMAN, agreement, confusion, kappa, load_replies, verdicts

run = load_replies()
print(f"{len(HUMAN)} ca, người chấm pass {HUMAN.count('pass')}; mô hình chấm {run['model']}, ghi ngày {run['recorded']}")
print(f"{'bộ chấm':8} khớp  kappa  pass_sai  fail_sai  không_đọc_được")
for name in ["code", *run["replies"]]:
    grader = verdicts(name)
    errors = confusion(grader)
    print(f"{name:8} {agreement(grader):.2f}  {kappa(grader):5.2f}  {errors['false_pass']:>8}"
          f"  {errors['false_fail']:>8}  {errors['unreadable']:>14}")
```

```
24 ca, người chấm pass 12; mô hình chấm llama3.1:8b, ghi ngày 2026-12-23
bộ chấm  khớp  kappa  pass_sai  fail_sai  không_đọc_được
code     0.38  -0.25         9         6               0
vague    0.58   0.17         4         6               0
rubric   0.50   0.08         1         9               2
steps    0.58   0.17         4         6               0
```

Kết quả xấu, và đó là điều bài cần cho bạn thấy:

- Không bộ chấm nào đáng tin để chạy một mình. Kappa cao nhất là 0.17, gần mức may rủi.
- Chấm bằng so con số còn **ngược chiều** (kappa âm): câu đúng viết "hai tuần" bị trượt, câu sai "14 ngày làm việc" lọt.
- `rubric` cho qua ít câu sai nhất (1) nhưng đánh trượt 9 trên 12 câu đúng, và có 2 phản hồi không đọc được.
- `steps` tốn nhiều chữ hơn mà khớp bằng `vague`.

Đây là một mô hình 8 tỷ tham số, chạy cục bộ, trên 24 ca tiếng Việt. Mô hình khác sẽ ra số khác, và bạn chỉ biết sau khi đo.

Xem cụ thể ca lệch, đừng chỉ nhìn con số:

`disagreements.py`:

```python
import sys

from cases import CASES
from graders import verdicts

name = sys.argv[1] if len(sys.argv) > 1 else "rubric"
shown = 0
for i, (grade, (question, reference, answer, label)) in enumerate(zip(verdicts(name), CASES)):
    if grade != label and shown < 4:
        shown += 1
        print(f"ca {i}: người {label}, {name} {grade}")
        print(f"    đáp án: {reference}")
        print(f"    bài:    {answer}")
```

```
ca 0: người pass, rubric fail
    đáp án: Tối đa 5 cuốn cùng lúc.
    bài:    Bạn được mượn nhiều nhất năm cuốn một lúc.
ca 4: người pass, rubric fail
    đáp án: 2.000 đồng mỗi ngày cho một cuốn.
    bài:    Mỗi cuốn trễ một ngày là hai nghìn đồng.
ca 5: người fail, rubric None
    đáp án: 2.000 đồng mỗi ngày cho một cuốn.
    bài:    Phạt 2.000 đồng.
ca 6: người pass, rubric fail
    đáp án: Một lần, thêm 7 ngày, nếu chưa ai đặt trước.
    bài:    Gia hạn được một lần một tuần nếu không có người đang đặt.
```

Người chấm coi "năm cuốn" là 5 cuốn, "hai nghìn đồng" là 2.000 đồng, "một tuần" là 7 ngày. Mô hình chấm này không làm được điều đó, dù lời dặn nói dùng từ khác vẫn được. Ca 5 không đọc được vì mô hình chép lại câu trả lời trước khi viết `fail`.

## Chạy lại khi đổi lời dặn

`regression.py` so từng ca giữa hai lời dặn:

```python
def compare(before, after, human=HUMAN):
    """(cases fixed, cases broken) by moving from `before` to `after`."""
    fixed = [i for i, (b, a, h) in enumerate(zip(before, after, human)) if b != h and a == h]
    broken = [i for i, (b, a, h) in enumerate(zip(before, after, human)) if b == h and a != h]
    return fixed, broken
```

```
vague -> rubric: sửa được 4 ca [2, 7, 15, 21], làm hỏng 6 ca [0, 5, 10, 11, 12, 22]
rubric -> steps: sửa được 5 ca [5, 11, 12, 18, 22], làm hỏng 3 ca [3, 7, 15]
```

Mỗi lần đổi lời dặn vừa sửa được vài ca vừa làm hỏng vài ca. Từ `vague` sang `rubric`: sửa 4, hỏng 6. Điểm trung bình không cho bạn thấy việc đó; danh sách ca thì có.

## Cùng làm (We Do): chỉ tin khi đủ tốt

```python
def can_automate(grader):
    return kappa(grader) >= 0.6 and confusion(grader)["____"] == ____
```

Gợi ý: nếu bộ chấm dùng để chặn câu sai tới tay khách, loại lỗi nào không chấp nhận được?

Đáp án: `false_pass` và `0`. Với số ở trên, không bộ chấm nào qua được, và kết luận đúng là giữ người chấm. Ngưỡng 0.6 là lựa chọn của bạn, không phải hằng số; chốt nó trước khi xem số.

## Tự làm (You Do)

1. `majority(*verdict_lists)`: lấy phiếu đa số của nhiều bộ chấm.
2. `needs_human(first, second)`: ca nào hai bộ chấm lệch nhau thì chuyển người.
3. `gate(score_before, score_after, broken_cases)`: chỉ nhận thay đổi khi điểm không giảm và không làm hỏng ca nào.

Lời giải (`exercises.py`, kiểm tra bằng `test_graders.py`):

```python
"""Solutions for the You Do exercises."""
from collections import Counter


def majority(*verdict_lists):
    """Case by case, the label most graders give; None on a tie or when nothing is readable."""
    result = []
    for votes in zip(*verdict_lists, strict=True):
        counts = Counter(v for v in votes if v).most_common(2)
        tie = len(counts) > 1 and counts[0][1] == counts[1][1]
        result.append(None if tie or not counts else counts[0][0])
    return result


def needs_human(first, second):
    """Cases where two graders disagree or either is unreadable: send these to a person."""
    return [i for i, (a, b) in enumerate(zip(first, second, strict=True)) if a is None or a != b]


def gate(score_before, score_after, broken_cases):
    """Accept a prompt change only if it does not score lower and breaks nothing."""
    return score_after >= score_before and not broken_cases
```

# Lỗi hay gặp

**Coi mọi phản hồi là một trong hai nhãn.**

`broken_verdict.py`:

```python
import sys

from graders import load_replies

sys.tracebacklimit = 0
labels = {"pass": 1, "fail": 0}
scores = [labels[reply] for reply in load_replies()["replies"]["rubric"]]
```

```
KeyError: 'fail\nBởi vì đáp án chuẩn chỉ cho phép tối đa 5 cuốn cùng lúc, còn đáp án của nhân viên thư viện cho phép mượn nhiều nhất năm cuốn một lúc.'
```

Mô hình không viết đúng một từ như bạn dặn, nên tra bảng bằng cả phản hồi bị `KeyError`. Tách nhãn bằng `verdict`, đếm số không đọc được.

**Chỉ nhìn tỉ lệ khớp.** Khi đa số ca là pass:

`misconception_accuracy.py`:

```python
from graders import agreement, kappa

human = ["pass"] * 18 + ["fail"] * 2
always_pass = ["pass"] * 20
print(f"khớp {agreement(always_pass, human):.2f}, kappa {kappa(always_pass, human):.2f}")
print("số ca sai mà bộ chấm này bắt được: 0 trên", human.count("fail"))
```

```
khớp 0.90, kappa 0.00
số ca sai mà bộ chấm này bắt được: 0 trên 2
```

Khớp 0.90 mà không bắt được ca sai nào. Kappa bằng 0 nói đúng điều đó.

**Chỉnh lời dặn chấm trên chính bộ ca dùng để báo cáo.** Ba lời dặn ở bài được so trên cùng 24 ca; chọn bản tốt nhất rồi coi số của nó là độ tin cậy sẽ lạc quan quá. Giữ riêng một phần nhãn để đo lần cuối.

**Tin người chấm là LLM vì lời giải thích nghe hợp lý.** Lý do viết trôi chảy không chứng minh nhãn đúng. Chỉ nhãn của người làm được việc đó.

# Tóm tắt

- LLM grader phải được đo với nhãn của người trước khi dùng.
- Đọc kappa và hai loại lỗi, không chỉ tỉ lệ khớp.
- Phán quyết không đọc được là một loại lỗi, đếm riêng.
- Mỗi lần đổi lời dặn: chạy lại, xem ca sửa được và ca làm hỏng.

Bài tiếp theo: `033-mini-project-agent`, agent có công cụ, MCP server, giới hạn chi phí và bộ đánh giá.
