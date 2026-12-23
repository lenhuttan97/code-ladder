---
title: "Trade-off kiến trúc: prompt, RAG, agent, fine-tune hay tự host"
track: llm/core
level: L4
prereqs:
  - tracks/llm/core/L3-senior/039-cost-latency-caching
  - tracks/llm/core/L3-senior/041-finetuning-lora
  - tracks/llm/core/L4-master/049-inference-optimization
status: verified
scene3d: null
sources:
  - https://www.anthropic.com/engineering/building-effective-agents  # bắt đầu từ giải pháp đơn giản nhất; workflow và agent; agent đổi độ trễ và chi phí lấy chất lượng
  - https://platform.claude.com/docs/en/about-claude/pricing  # giá token của Claude Haiku 5.5 (xem ngày 2026-12-23)
  - https://platform.claude.com/docs/en/build-with-claude/prompt-caching  # độ dài tối thiểu được cache theo mô hình (xem ngày 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn thiết kế đơn giản nhất đạt yêu cầu, và nói vì sao.
2. So chi phí của nhét cả tài liệu, prompt caching và RAG bằng phép tính.
3. Đo bước tìm tài liệu trước khi đổ lỗi cho mô hình.
4. Tính điểm hòa vốn giữa dùng API và tự host.

# Giải thích

Các bài trước cho bạn nhiều công cụ: prompt, RAG (025), agent (029), fine-tune (041), tự host (042). Bài này là về việc **không** dùng quá tay.

## 1. Leo thang từng bậc

```text
code thường → một lần gọi mô hình → thêm tài liệu (RAG) → workflow nhiều bước → agent → fine-tune, tự host
```

Bài viết *Building effective agents* của Anthropic khuyên tìm giải pháp đơn giản nhất và chỉ thêm phức tạp khi cần; hệ agent thường đổi độ trễ và chi phí lấy chất lượng. Mỗi bậc thêm một thứ phải vận hành và một chỗ có thể hỏng.

## 2. Quyết định bằng eval, không bằng cảm giác

Với mỗi bậc, hỏi: bộ eval (bài 020, 032) đã đạt ngưỡng chưa? Đạt thì dừng. Chưa đạt thì xem **lỗi loại nào** rồi mới leo.

## 3. Ba con số cần có

- **Chất lượng** trên bộ ca của chính bạn.
- **Chi phí** mỗi tháng: số request × (token vào × giá + token ra × giá).
- **Độ trễ** và công vận hành.

# Ví dụ

Chạy tất cả bằng `bash run.sh` (chỉ cần Python). Ba bài toán. Bài này **không gọi mô hình**: nó đo phần tìm kiếm và phần code thường bằng cách chạy thật, còn chi phí tính từ giá công bố. Chất lượng câu trả lời của mô hình bạn phải tự đo bằng eval.

## Ví dụ mẫu (I Do): hỏi đáp chính sách cửa hàng

`policy.py` có 12 mục chính sách tự viết và 10 câu hỏi theo cách khách hay nói, mỗi câu ghi mục đúng. Trước hết, tìm từ khóa (BM25) đưa được mục đúng vào top mấy?

`retrieval.py`:

```python
def rank(query, sections, k1=1.5, b=0.75):
    """Section names, best first."""
    docs = {name: words(text) for name, text in sections.items()}
    average = sum(map(len, docs.values())) / len(docs)

    def score(doc):
        total = 0.0
        for word in set(words(query)):
            containing = sum(word in other for other in docs.values())
            if word in doc:
                idf = math.log(1 + (len(docs) - containing + 0.5) / (containing + 0.5))
                count = doc.count(word)
                total += idf * count * (k1 + 1) / (count + k1 * (1 - b + b * len(doc) / average))
        return total

    return sorted(docs, key=lambda name: score(docs[name]), reverse=True)


def recall_at(k, questions, sections):
    """Share of questions whose answering section is among the top k."""
    return sum(gold in rank(question, sections)[:k] for question, gold in questions) / len(questions)
```

`costs.py`:

```python
def monthly(requests, input_tokens, output_tokens, cached_tokens=0, prices=PRICES):
    """USD per month. cached_tokens is the part of the input read from the prompt cache."""
    if cached_tokens < MINIMUM_CACHED:
        cached_tokens = 0
    per_request = (
        (input_tokens - cached_tokens) * prices["input"]
        + cached_tokens * prices["cache_read"]
        + output_tokens * prices["output"]
    ) / 1e6
    return requests * per_request
```

`demo_policy.py`:

```python
from costs import monthly, tokens
from policy import QUESTIONS, SECTIONS
from retrieval import recall_at

for k in (1, 3, 5):
    print(f"keyword search: right section in the top {k}: {recall_at(k, QUESTIONS, SECTIONS):.0%}")

whole = tokens("\n".join(SECTIONS.values()))
print(f"policy: {len(SECTIONS)} sections, about {whole} tokens")
for size, label in ((1, "this policy"), (100, "100 times longer")):
    document = whole * size
    top3 = whole * 3 // len(SECTIONS)
    everything = monthly(100_000, document + 50, 100)
    cached = monthly(100_000, document + 50, 100, cached_tokens=document)
    rag = monthly(100_000, top3 + 50, 100)
    print(f"{label:17} 100k questions/month: whole ${everything:.2f}, whole+cache ${cached:.2f}, RAG ${rag:.2f}")
```

```
keyword search: right section in the top 1: 80%
keyword search: right section in the top 3: 90%
keyword search: right section in the top 5: 100%
policy: 12 sections, about 181 tokens
this policy       100k questions/month: whole $7.31, whole+cache $7.31, RAG $5.95
100 times longer  100k questions/month: whole $186.50, whole+cache $23.60, RAG $5.95
```

Đọc kết quả:

- **Tài liệu ngắn** (khoảng 181 token): nhét cả tài liệu tốn $7.31 một tháng cho 100 nghìn câu, hơn RAG hơn một đô. Cache không giúp vì dưới ngưỡng 512 token. RAG còn bỏ sót 1 trong 10 câu ở top 3. Chọn **nhét cả**: rẻ công, không sót.
- **Tài liệu dài gấp 100**: nhét cả là $186.50, có cache là $23.60, RAG là $5.95. Lúc này mới đáng cân nhắc: cache đơn giản và không sót; RAG rẻ hơn nữa nhưng phải dựng và đo bước tìm.

Con số dùng ước lượng 4 ký tự một token, coi cache luôn còn nóng và bỏ qua phí ghi cache. Với tài liệu dài gấp 100, `recall` cũng phải đo lại: nhiều mục hơn thì tìm khó hơn.

## Bài toán 2: lấy mã đơn từ tin nhắn

`orders.py`:

```python
# module: find the order code in a message without any model
import re

CASES = [
    ("Đơn DH-1042 trễ rồi", "DH-1042"),
    ("kiểm tra giúp dh 2210 với", "DH-2210"),
    ("mã đơn: DH3301.", "DH-3301"),
    ("Mình chưa đặt đơn nào, chỉ hỏi giá", None),
    ("đơn DH-55 của tôi", None),
    ("hóa đơn số 4410 nhé", None),
    ("đơn đê hát một nghìn không trăm bốn hai", "DH-1042"),
    ("DH-7001 và DH-7002 đều chưa tới", "DH-7001"),
]


def find_code(message):
    match = re.search(r"\bdh[- ]?(\d{4})\b", message, re.IGNORECASE)
    return f"DH-{match[1]}" if match else None


def failures():
    return [(message, find_code(message)) for message, expected in CASES if find_code(message) != expected]
```

`demo_orders.py`:

```python
from orders import CASES, failures

wrong = failures()
print(f"regex: {len(CASES) - len(wrong)}/{len(CASES)} right, $0")
for message, got in wrong:
    print(f"  missed: {message!r} -> {got}")
```

```
regex: 7/8 right, $0
  missed: 'đơn đê hát một nghìn không trăm bốn hai' -> None
```

Regex đúng 7 trên 8 ca, miễn phí, tức thì, luôn cho cùng kết quả. Ca sót là mã đọc bằng chữ. Cách hợp lý là **code trước, mô hình cho phần code không xử lý được**: chỉ gọi khi regex trả `None` mà tin nhắn có vẻ nói về đơn hàng.

## Bài toán 3: phân loại số lượng lớn, API hay tự host?

`demo_volume.py`:

```python
from costs import break_even_requests, monthly

INPUT, OUTPUT = 400, 20  # tokens of one classification request
for requests in (10_000, 1_000_000, 100_000_000):
    print(f"{requests:>11,} requests/month: API ${monthly(requests, INPUT, OUTPUT):,.2f}")
for server in (200, 1500):  # assumed monthly price of a rented GPU server, check your provider
    print(f"server ${server}/month breaks even at {break_even_requests(server, INPUT, OUTPUT) / 1e6:.0f} million requests")
```

```
     10,000 requests/month: API $0.50
  1,000,000 requests/month: API $50.00
100,000,000 requests/month: API $5,000.00
server $200/month breaks even at 4 million requests
server $1500/month breaks even at 30 million requests
```

Máy thuê tốn tiền cố định dù rảnh. Với giá máy **giả định** ở trên, dưới vài triệu request một tháng thì API rẻ hơn. Điểm hòa vốn chưa tính công vận hành, và chỉ có nghĩa nếu mô hình tự host đạt cùng ngưỡng eval, chạy nổi lượng đó trên một máy.

## Cùng làm (We Do): hòa vốn

API tốn $0.00005 một request. Máy thuê $600 một tháng. Điền:

```text
hòa vốn = ____ / ____ = ____ request/tháng
ở 5 triệu request: API $____, rẻ hơn là ____
```

Gợi ý: chi phí cố định chia chi phí mỗi request.

Đáp án: `600 / 0.00005 = 12 000 000`; API `$250`, API rẻ hơn.

## Tự làm (You Do)

1. `missed(questions, sections, k)`: liệt kê câu mà bước tìm bỏ sót và mục nó xếp đầu. Đọc chúng và đoán vì sao.
2. `cache_saving(...)`: tiền tiết kiệm mỗi tháng nhờ cache tài liệu.
3. `choose(...)`: từ kết quả eval và tính chất bài toán, trả `"code"`, `"prompt"`, `"rag"`, `"workflow"`, `"agent"` hoặc `"fine-tune"`.

Lời giải (`solutions.py`, được test trong `test_tradeoffs.py`):

```python
# module: solutions for the exercises
from costs import monthly
from retrieval import rank


def missed(questions, sections, k):
    """The questions whose section is not in the top k, with what came first."""
    return [(q, rank(q, sections)[0]) for q, gold in questions if gold not in rank(q, sections)[:k]]


def cache_saving(requests, document_tokens, question_tokens, output_tokens):
    """USD saved per month by caching the document. 0 when it is too short to cache."""
    total = document_tokens + question_tokens
    return monthly(requests, total, output_tokens) - monthly(requests, total, output_tokens, document_tokens)


def choose(*, code_passes, prompt_passes, needs_documents, needs_actions, steps_known):
    """The simplest design that fits, given what the evaluation said."""
    if code_passes:
        return "code"
    if needs_actions:
        return "workflow" if steps_known else "agent"
    if needs_documents:
        return "rag"
    return "prompt" if prompt_passes else "fine-tune"
```

`choose` là bản rút gọn để nhớ thứ tự câu hỏi. Dự án thật có thể cần cả RAG lẫn workflow.

# Lỗi hay gặp

`misconceptions.py`:

```python
from costs import monthly
from policy import QUESTIONS, SECTIONS
from retrieval import recall_at

print("1. testing retrieval with questions copied from the document")
copied = [(text.split(",")[0], name) for name, text in SECTIONS.items()]
print(f"  copied wording: {recall_at(1, copied, SECTIONS):.0%}, customers' wording: {recall_at(1, QUESTIONS, SECTIONS):.0%}")

print("2. counting input tokens only")
print(f"  input only : ${monthly(100_000, 500, 0):.2f}")
print(f"  with output: ${monthly(100_000, 500, 500):.2f}")

print("3. a server is not free when it waits")
for busy in (1.0, 0.1):
    print(f"  ${1500 / (30e6 * busy) * 1e6:.0f} per million requests at {busy:.0%} of a 30M/month capacity")
```

```
1. testing retrieval with questions copied from the document
  copied wording: 100%, customers' wording: 80%
2. counting input tokens only
  input only : $5.00
  with output: $30.00
3. a server is not free when it waits
  $50 per million requests at 100% of a 30M/month capacity
  $500 per million requests at 10% of a 30M/month capacity
```

1. **Thử bước tìm bằng câu chép từ tài liệu.** Được 100%, khách thật thì 80%. Lấy câu hỏi từ người dùng.
2. **Chỉ đếm token vào.** Token ra đắt gấp năm; câu trả lời dài đổi hẳn hóa đơn.
3. **Tính máy tự host như lúc nào cũng bận.** Bận 10% thì mỗi request đắt gấp mười.
4. **Chọn agent vì nghe mạnh.** Việc có các bước biết trước thì viết workflow: rẻ hơn, dễ test hơn.
5. **Fine-tune để dạy chính sách.** Chính sách đổi là phải huấn luyện lại.

# Tóm tắt

- Dừng ở bậc đơn giản nhất đạt eval.
- Việc code làm được thì dùng code.
- Tài liệu ngắn: nhét cả. Dài: cache, rồi mới tới RAG.
- Đo bước tìm riêng, bằng câu hỏi thật.
- Tự host chỉ rẻ khi đủ tải và đạt cùng chất lượng.

Bài tiếp theo: `051-capstone-teaching`, giải thích lại cho người mới.
