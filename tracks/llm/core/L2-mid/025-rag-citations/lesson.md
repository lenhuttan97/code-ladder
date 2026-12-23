---
title: "RAG có trích dẫn"
track: llm/core
level: L2
prereqs:
  - tracks/llm/core/L1-junior/017-structured-output
  - tracks/llm/core/L2-mid/024-chunking
status: verified
scene3d: null
sources:
  - https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
  - https://platform.claude.com/docs/en/build-with-claude/citations  # tính năng Citations và hình dạng citation (đọc 2026-12-23)
  - https://docs.ollama.com/api/chat  # gọi mô hình cục bộ để đo
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Ghép đoạn tìm được vào prompt, mỗi đoạn có số và nguồn.
2. Kiểm tra bằng code rằng câu trả lời trích đúng tài liệu đã gửi.
3. Cho mô hình một lối thoát khi tài liệu không có đáp án, và đo cái giá của lối thoát đó.
4. Phân biệt trích dẫn hợp lệ với câu trả lời đúng.

# Giải thích

Bài 024 đã tìm được đúng đoạn. **RAG** (retrieval-augmented generation) thêm bước cuối: đưa các đoạn đó vào prompt, để mô hình trả lời dựa trên chúng.

```text
câu hỏi → tìm đoạn → ghép vào prompt → mô hình trả lời → kiểm tra nguồn
```

## Ba việc prompt phải làm

- **Đánh số tài liệu**, ghi nguồn của từng đoạn, để câu trả lời chỉ ngược lại được.
- **Giới hạn nguồn**: chỉ dùng tài liệu được đưa.
- **Cho phép không biết**: khi tài liệu thiếu, trả đúng một câu đã định. Câu cố định thì code nhận ra được.

Tài liệu của Anthropic về giảm bịa đặt khuyên đúng ba việc này, và nhắc rằng chúng giảm chứ không xóa được lỗi.

## Về các output trong bài

Câu trả lời của "Claude" trong bài đến từ server giả `fake_claude.py`: **viết sẵn**, không phải mô hình nghĩ ra. Nó cho bạn thấy code gửi gì và xử lý ra sao. Chạy với khóa thật: đặt `ANTHROPIC_API_KEY` và tạo `anthropic.Anthropic()` không tham số.

Số đo **chất lượng** thì lấy từ một mô hình thật chạy trên máy, `llama3.1:8b` qua Ollama, ghi lại ngày 2026-12-23. Đó là mô hình nhỏ; số của mô hình khác sẽ khác.

# Ví dụ

## Ví dụ mẫu (I Do): trả lời từ ba đoạn

Ba tài liệu cửa hàng nằm ở `docs/returns.md`, `docs/shipping.md` và `docs/warranty.md`; câu hỏi nằm ở `questions.py`. `retrieve.py` chia tài liệu theo mục (bài 024) và xếp hạng bằng vector `e5`, ghi sẵn trong `vectors.json` bằng `make_vectors.py`. `prompt.py` chứa lời dặn và phép kiểm tra:

```python
def build_user(question, hits):
    documents = "\n".join(
        f'<document id="{i}" source="{source}">\n{text}\n</document>'
        for i, (_, source, text) in enumerate(hits, 1)
    )
    return f"<documents>\n{documents}\n</documents>\n\nCâu hỏi: {question}"


def cited_ids(answer):
    return {int(n) for n in re.findall(r"\[(\d+)\]", answer)}


def check_answer(answer, hits):
    """The sources an answer cites; [] for a refusal. Raises ValueError when the answer cannot be trusted."""
    if answer.strip() == REFUSAL:
        return []
    ids = cited_ids(answer)
    if not ids:
        raise ValueError("answer cites no document")
    unknown = sorted(i for i in ids if not 1 <= i <= len(hits))
    if unknown:
        raise ValueError(f"answer cites documents that were not sent: {unknown}")
    return [hits[i - 1][1] for i in sorted(ids)]
```

`SYSTEM` trong cùng file:

```text
Bạn trả lời câu hỏi của khách hàng, chỉ dựa vào các tài liệu được đưa.
Sau mỗi ý, ghi số tài liệu làm nguồn trong ngoặc vuông, ví dụ [2].
Nếu tài liệu không chứa câu trả lời, chỉ viết đúng câu: Không đủ thông tin trong tài liệu.
Không dùng kiến thức ngoài tài liệu.
```

`rag.py`:

```python
def answer(client, question):
    """(answer text, cited source labels)."""
    hits = search(question)
    response = client.messages.create(
        model=MODEL,
        max_tokens=500,
        system=SYSTEM,
        messages=[{"role": "user", "content": build_user(question, hits)}],
    )
    text = "".join(block.text for block in response.content if block.type == "text")
    return text, check_answer(text, hits)
```

`demo.py`:

```python
import anthropic

from fake_claude import FakeClaude
from rag import answer

with FakeClaude(["Phụ kiện như cáp và củ sạc được bảo hành 6 tháng [1].",
                 "Không đủ thông tin trong tài liệu."]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    for question in ["Củ sạc được bảo hành bao lâu?", "Số điện thoại tổng đài là bao nhiêu?"]:
        text, sources = answer(client, question)
        print("Hỏi:", question)
        print("Đáp:", text)
        print("Nguồn:", sources)
    sent = fake.requests[0]["body"]["messages"][0]["content"]

print("--- prompt của câu đầu (đoạn đầu tiên) ---")
print(sent.split("</document>")[0])
```

```
Hỏi: Củ sạc được bảo hành bao lâu?
Đáp: Phụ kiện như cáp và củ sạc được bảo hành 6 tháng [1].
Nguồn: ['Bảo hành > Thời gian']
Hỏi: Số điện thoại tổng đài là bao nhiêu?
Đáp: Không đủ thông tin trong tài liệu.
Nguồn: []
--- prompt của câu đầu (đoạn đầu tiên) ---
<documents>
<document id="1" source="Bảo hành > Thời gian">
Thiết bị điện tử được 12 tháng. Phụ kiện như cáp và củ sạc được 6 tháng. Pin rời được 3 tháng. Thời gian tính từ ngày giao thành công.
```

Code đổi `[1]` thành tên mục thật. Người đọc bấm vào đó mà kiểm chứng được.

## Citations của API

Tự đánh số thì mô hình có thể ghi số sai. Claude API có sẵn tính năng **Citations**: gửi mỗi đoạn là một khối `document` bật `citations`, câu trả lời mang theo đoạn trích và vị trí ký tự.

`citations_demo.py`:

```python
import anthropic

from fake_claude import FakeClaude, message
from rag import MODEL
from retrieve import search

QUESTION = "Củ sạc được bảo hành bao lâu?"
hits = search(QUESTION)
documents = [
    {
        "type": "document",
        "source": {"type": "text", "media_type": "text/plain", "data": text},
        "title": source,
        "citations": {"enabled": True},
    }
    for _, source, text in hits
]

fragment = "Phụ kiện như cáp và củ sạc được 6 tháng."
start = hits[0][2].index(fragment)
scripted = {
    "type": "text",
    "text": "Củ sạc được bảo hành 6 tháng.",
    "citations": [{
        "type": "char_location", "cited_text": fragment, "document_index": 0,
        "document_title": hits[0][1], "start_char_index": start, "end_char_index": start + len(fragment),
    }],
}

with FakeClaude([message(scripted)]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    response = client.messages.create(
        model=MODEL,
        max_tokens=500,
        messages=[{"role": "user", "content": documents + [{"type": "text", "text": QUESTION}]}],
    )

for block in response.content:
    print(block.text)
    for citation in block.citations or []:
        original = hits[citation.document_index][2]
        print(f"  nguồn: {citation.document_title}")
        print(f"  trích: {original[citation.start_char_index:citation.end_char_index]}")
```

```
Củ sạc được bảo hành 6 tháng.
  nguồn: Bảo hành > Thời gian
  trích: Phụ kiện như cáp và củ sạc được 6 tháng.
```

Theo tài liệu, `cited_text` do API cắt ra từ văn bản bạn gửi, nên vị trí luôn trỏ vào tài liệu có thật; trong bài, server giả điền sẵn các số đó. Tính năng này không dùng chung được với structured outputs (bài 017): gửi cả hai thì API trả lỗi 400.

## Đo trên mô hình thật

`record_ollama.py` đã hỏi `llama3.1:8b` 16 câu: 10 câu có đáp án trong tài liệu, 6 câu không. Mỗi câu hỏi hai lần: `plain` chỉ bảo "dựa vào tài liệu", `grounded` dùng `SYSTEM` ở trên. `score_run.py` chấm bản ghi:

```python
"""Score the recorded answers of a real local model."""
import json
from pathlib import Path

from prompt import REFUSAL, cited_ids
from questions import ANSWERABLE, UNANSWERABLE

run = json.loads(Path(__file__).with_name("ollama_run.json").read_text(encoding="utf-8"))


def refused(answer):
    return answer.strip() == REFUSAL


print(f"mô hình {run['model']}, ghi ngày {run['recorded']}")
for name, answers in run["answers"].items():
    correct = sum(fact in answers[q] for q, fact in ANSWERABLE)
    wrongly_refused = sum(refused(answers[q]) for q, _ in ANSWERABLE)
    cited = sum(bool(cited_ids(answers[q])) for q, _ in ANSWERABLE)
    print(f"[{name}]")
    print(f"  có đáp án trong tài liệu: đúng {correct}/{len(ANSWERABLE)}, từ chối nhầm {wrongly_refused}, có trích số {cited}")
    print(f"  không có đáp án: từ chối đúng câu mẫu {sum(refused(answers[q]) for q in UNANSWERABLE)}/{len(UNANSWERABLE)}")
```

```
mô hình llama3.1:8b, ghi ngày 2026-12-23
[plain]
  có đáp án trong tài liệu: đúng 10/10, từ chối nhầm 0, có trích số 0
  không có đáp án: từ chối đúng câu mẫu 0/6
[grounded]
  có đáp án trong tài liệu: đúng 7/10, từ chối nhầm 3, có trích số 7
  không có đáp án: từ chối đúng câu mẫu 6/6
```

Đọc kỹ, vì kết quả không đẹp hẳn về một phía:

- `grounded` từ chối đúng cả 6 câu không có đáp án, nhưng **từ chối nhầm 3 trên 10** câu có đáp án, dù đoạn chứa đáp án nằm ngay trong prompt.
- `plain` trả lời đúng cả 10, không trích nguồn nào. Dòng "từ chối đúng câu mẫu 0/6" chỉ có nghĩa là nó không biết câu mẫu; phần lớn câu trả lời của nó vẫn nói là không tìm thấy, bằng lời khác nhau.
- "Đúng" ở đây là câu trả lời chứa con số hoặc cụm từ mong đợi, một phép chấm thô.

`show_run.py` in hai trường hợp đáng xem:

```
Hỏi: Bảo hành màn hình bị điểm chết thế nào?
  plain   : Câu trả lời: Không được bảo hành. Hao mòn bình thường như trầy vỏ không tính là lỗi.
  grounded: Không đủ thông tin trong tài liệu.
Hỏi: Thùng hàng bị bẹp thì làm gì?
  plain   : Theo tài liệu được đưa, nếu thùng hàng bị móp hoặc rách, bạn cần quay video lúc mở và báo lại trong vòng 48 giờ.
  grounded: Không đủ thông tin trong tài liệu.
```

Câu màn hình điểm chết: tài liệu không nói gì, `plain` vẫn kết luận "không được bảo hành" từ một câu về trầy vỏ. Khách đọc sẽ tin. Câu thùng hàng bẹp: `grounded` từ chối, dù tài liệu viết "Hộp móp hoặc rách thì...".

Vậy lời dặn "không biết thì nói" có giá. Siết quá thì mô hình nhỏ bỏ cả câu nó trả lời được. Mỗi lần đổi lời dặn, đo lại **cả hai** nhóm câu hỏi (bài 020).

## Cùng làm (We Do): từ chối sớm khi không tìm được gì

Thêm lớp chặn trước khi gọi mô hình:

```python
def answer_or_refuse(client, question):
    if not search(question):
        return ____, []
    return answer(client, ____)
```

Gợi ý: trả về đúng câu mà phần còn lại của code đã nhận ra.

Đáp án: `REFUSAL` và `question`. Chú ý: với tìm theo vector, `search` luôn trả `k` đoạn nếu kho không rỗng, nên lớp chặn này chỉ bắt được kho rỗng. Xem lỗi đầu tiên bên dưới.

## Tự làm (You Do)

1. `refs_in_order(answer)`: các số được trích, theo thứ tự xuất hiện, không lặp.
2. `footnotes(answer, hits)`: câu trả lời kèm một dòng nguồn cho mỗi số.
3. `numbers_not_in_sources(answer, hits)`: con số nào trong câu trả lời không có trong tài liệu được trích.

Lời giải (`exercises.py`, kiểm tra bằng `test_rag.py`):

```python
"""Solutions for the You Do exercises."""
import re


def refs_in_order(answer):
    """Cited numbers in order of first appearance."""
    return list(dict.fromkeys(int(n) for n in re.findall(r"\[(\d+)\]", answer)))


def footnotes(answer, hits):
    """The answer followed by one "[n] source" line per cited document."""
    lines = [f"[{i}] {hits[i - 1][1]}" for i in refs_in_order(answer)]
    return "\n".join([answer, *lines])


def numbers_not_in_sources(answer, hits):
    """Numbers stated by the answer that appear in none of the documents it cites."""
    cited = " ".join(hits[i - 1][2] for i in refs_in_order(answer))
    stated = re.findall(r"\d+(?:\.\d+)*", re.sub(r"\[\d+\]", "", answer))
    known = set(re.findall(r"\d+(?:\.\d+)*", cited))
    return [n for n in stated if n not in known]
```

Bài 3 bắt được loại bịa số mà `check_answer` để lọt, nhưng không bắt được câu đảo ý.

# Lỗi hay gặp

**Dùng điểm tìm kiếm để quyết định "không biết".**

`misconception_threshold.py`:

```python
from questions import ANSWERABLE, UNANSWERABLE
from retrieve import search

answerable = [search(q)[0][0] for q, _ in ANSWERABLE]
unanswerable = [search(q)[0][0] for q in UNANSWERABLE]
print(f"điểm cao nhất, câu CÓ đáp án:    {min(answerable):.3f} đến {max(answerable):.3f}")
print(f"điểm cao nhất, câu KHÔNG đáp án: {min(unanswerable):.3f} đến {max(unanswerable):.3f}")
```

```
điểm cao nhất, câu CÓ đáp án:    0.823 đến 0.913
điểm cao nhất, câu KHÔNG đáp án: 0.770 đến 0.865
```

Hai khoảng chồng lên nhau: câu giao hàng nước ngoài (không có đáp án) được điểm cao hơn vài câu có đáp án, vì nó cùng chủ đề. Điểm đo "cùng chủ đề", không đo "có câu trả lời".

**Trích một số không tồn tại.** Gửi 3 tài liệu, câu trả lời ghi `[4]`:

`broken_unknown_source.py`:

```python
import sys

from prompt import check_answer
from retrieve import search

sys.tracebacklimit = 0
hits = search("Củ sạc được bảo hành bao lâu?")
check_answer("Củ sạc được bảo hành 24 tháng [4].", hits)
```

```
ValueError: answer cites documents that were not sent: [4]
```

Đừng hiển thị câu trả lời này. Hỏi lại hoặc chuyển cho người.

**Tưởng số hợp lệ là câu trả lời đúng.**

`misconception_valid_number.py`:

```python
from prompt import check_answer
from retrieve import search

hits = search("Củ sạc được bảo hành bao lâu?")
print(check_answer("Củ sạc được bảo hành 24 tháng [1].", hits))
```

```
['Bảo hành > Thời gian']
```

Tài liệu ghi 6 tháng, câu trả lời ghi 24 tháng, `check_answer` vẫn cho qua vì `[1]` có thật. Kiểm tra số trích chỉ chứng minh mô hình **chỉ vào** tài liệu, chưa chứng minh tài liệu **ủng hộ** câu đó.

**Đưa tài liệu lạ vào prompt mà tin nó.** Đoạn tìm được là dữ liệu; nếu người ngoài sửa được kho, họ cài được lời dặn vào đó. Bài 037 nói về prompt injection.

# Tóm tắt

- RAG: tìm đoạn, đánh số, ghép vào prompt, trả lời kèm nguồn.
- Một câu từ chối cố định để code nhận ra; đo cả từ chối đúng lẫn từ chối nhầm.
- Code kiểm tra được số trích có thật; đúng nội dung cần đo bằng bộ đánh giá.
- Citations của API trả đoạn trích và vị trí, không dùng chung với structured outputs.

Bài tiếp theo: `026-hybrid-search-rerank`, làm bước tìm tốt hơn.
