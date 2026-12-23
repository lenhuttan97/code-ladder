---
title: "Chia tài liệu thành đoạn"
track: llm/core
level: L2
prereqs:
  - tracks/llm/core/L2-mid/023-semantic-search
status: verified
scene3d: null
sources:
  - https://www.anthropic.com/engineering/contextual-retrieval
  - https://huggingface.co/intfloat/multilingual-e5-small  # tiền tố và giới hạn 512 token
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chia tài liệu theo số ký tự, theo đoạn văn và theo mục.
2. Đo bước tìm bằng recall@k và MRR trên bộ câu hỏi có đáp án.
3. So các cách chia công bằng, ở cùng một lượng ngữ cảnh.
4. Giải thích vì sao đoạn quá ngắn hoặc quá dài đều có giá.

# Giải thích

Bài 023 lưu mỗi câu thành một vector. Tài liệu thật dài nhiều trang, nên phải cắt thành **đoạn** (chunk): mỗi đoạn một vector, và chính đoạn đó được đưa vào prompt khi trả lời (bài 025). Một vector cho cả tài liệu thì trộn nhiều ý, và mô hình embedding còn cắt bỏ phần vượt giới hạn (với `e5` là 512 token).

Anthropic cho biết: nếu cả kho dưới khoảng 200.000 token thì có thể đưa hết vào prompt, không cần tìm. Bài này dành cho lúc kho lớn hơn, hoặc khi bạn muốn trả ít token hơn cho mỗi câu hỏi.

## Ba cách chia

| Cách | Cắt ở đâu | Rủi ro |
|---|---|---|
| Theo số ký tự | mỗi `size` ký tự | cắt giữa câu, giữa từ |
| Theo đoạn văn | ở dòng trống, gộp tới khi đầy | tiêu đề tách khỏi nội dung |
| Theo mục | ở tiêu đề `##`, gắn tên tài liệu và tên mục vào đầu | mục quá dài vẫn phải cắt tiếp |

**Gối đầu** (overlap): đoạn sau lặp lại phần cuối đoạn trước, để một câu nằm trên ranh giới vẫn còn nguyên ở một đoạn.

## Đo thế nào

Mỗi câu hỏi có một mẩu câu trả lời viết sẵn. Một đoạn **đúng** khi chứa trọn mẩu đó.

- **recall@k**: tỉ lệ câu hỏi có đoạn đúng trong `k` kết quả đầu.
- **MRR**: trung bình của `1 / vị trí đoạn đúng`; không có đoạn đúng thì tính 0.
- **đứt**: số câu hỏi mà câu trả lời bị cắt đôi, không đoạn nào chứa trọn. Không cách tìm nào cứu được.

# Ví dụ

## Ví dụ mẫu (I Do): ba tài liệu, 18 câu hỏi

`docs/` có ba tài liệu cửa hàng (đổi trả, giao hàng, bảo hành). `questions.py` có 18 câu hỏi, mỗi câu kèm tên file và mẩu trả lời. Tất cả do người viết bài soạn.

`chunking.py` định nghĩa các cách chia:

```python
def by_chars(text, size, overlap=0):
    """Fixed windows of `size` characters; each repeats the last `overlap` characters of the one before."""
    step = size - overlap
    return [text[start : start + size] for start in range(0, len(text) - overlap, step)]


def by_paragraphs(text, size):
    """Join whole paragraphs while the chunk stays within `size` characters."""
    chunks = []
    for paragraph in text.strip().split("\n\n"):
        if chunks and len(chunks[-1]) + len(paragraph) + 2 <= size:
            chunks[-1] += "\n\n" + paragraph
        else:
            chunks.append(paragraph)
    return chunks


def by_sections(text):
    """One chunk per "## " section, headed by the document title and the section title."""
    title, *sections = text.strip().split("\n## ")
    heading = title.splitlines()[0].removeprefix("# ")
    chunks = [title]
    for section in sections:
        name, body = section.split("\n", 1)
        chunks.append(f"{heading} > {name}\n{body.strip()}")
    return chunks
```

Nhìn đoạn thật trước khi đo:

`show_chunks.py`:

```python
from chunking import by_chars, by_sections, documents

text = documents()["doi-tra.md"]
for chunk in by_chars(text, 100)[1:4]:
    print(repr(chunk))
print("---")
print(by_sections(text)[1])
```

```
'ổi, khi nào được trả và tiền về bằng cách nào. Mọi mốc thời gian tính theo ngày trên lịch.\n\n## Đổi h'
'àng\n\nThời hạn là 15 ngày kể từ lúc nhận. Sản phẩm còn tem, còn hộp và chưa qua sử dụng. Bạn mang tới'
' bất kỳ cửa hàng nào hoặc đặt lịch lấy hàng tại nhà. Đổi cỡ và đổi màu không mất phí. Nếu mẫu mới đắ'
---
Chính sách đổi trả > Đổi hàng
Thời hạn là 15 ngày kể từ lúc nhận. Sản phẩm còn tem, còn hộp và chưa qua sử dụng. Bạn mang tới bất kỳ cửa hàng nào hoặc đặt lịch lấy hàng tại nhà. Đổi cỡ và đổi màu không mất phí. Nếu mẫu mới đắt hơn, bạn trả thêm phần chênh lệch. Nếu rẻ hơn, phần dư được cộng vào ví cửa hàng.
```

Cắt theo ký tự chia đôi từ "Đổi hàng". Cắt theo mục giữ trọn ý và mang theo câu "đang nói về cái gì": mục chỉ ghi "Thời hạn là 15 ngày", tiêu đề mới cho biết đó là hạn **đổi**.

Vector của mọi đoạn và câu hỏi được `make_vectors.py` ghi vào `vectors.json` (mô hình `e5`, ngày 2026-12-23), nên đo không cần mạng.

`evaluate.py`:

```python
def position(ranked, file, fragment):
    """1-based position of the first right chunk, or None if no chunk holds the answer."""
    return next((i for i, chunk in enumerate(ranked, 1) if is_right(chunk, file, fragment)), None)


def recall_at(found, k):
    return sum(p is not None and p <= k for p in found) / len(found)


def mrr(found):
    return sum(1 / p for p in found if p) / len(found)
```

`compare.py`:

```python
from chunking import STRATEGIES, chunks_for
from evaluate import mrr, positions, recall_at

print(f"{'cách chia':16} {'đoạn':>4} {'dài TB':>6} {'đứt':>3}  r@1   r@3   MRR")
for name in STRATEGIES:
    chunks = chunks_for(name)
    found = positions(name)
    length = sum(len(chunk) for _, chunk in chunks) // len(chunks)
    print(f"{name:16} {len(chunks):>4} {length:>6} {found.count(None):>3}"
          f"  {recall_at(found, 1):.2f}  {recall_at(found, 3):.2f}  {mrr(found):.2f}")
```

```
cách chia        đoạn dài TB đứt  r@1   r@3   MRR
100 ký tự          30     94   8  0.22  0.28  0.28
200 ký tự          16    177   4  0.44  0.67  0.55
200 + gối 50       20    184   1  0.44  0.83  0.65
400 ký tự           9    315   2  0.67  0.78  0.74
800 ký tự           6    473   0  0.89  0.94  0.92
đoạn văn ≤ 400     10    282   0  0.78  0.94  0.88
theo mục           15    196   0  0.83  0.94  0.89
mục, bỏ tiêu đề    15    169   0  0.67  0.89  0.80
```

Đọc bảng này dễ kết luận "800 ký tự tốt nhất": recall@1 là 0.89. Khoan. Đoạn 800 ký tự dài gấp đôi rưỡi đoạn theo mục, và cả kho chỉ có 6 đoạn: chọn trúng 1 trong 6 dễ hơn 1 trong 15, và mỗi đoạn trúng kéo theo nhiều chữ thừa vào prompt.

## So ở cùng một lượng ngữ cảnh

Cái ta trả tiền là số chữ đưa vào prompt. `found_within` lấy các đoạn xếp đầu cho tới khi vượt ngân sách ký tự:

`evaluate.py`:

```python
def found_within(strategy, budget):
    """Questions answered when top chunks are added until the next one would pass `budget` characters."""
    chunks = chunks_for(strategy)
    hits = 0
    for question, file, fragment in QUESTIONS:
        used = 0
        for chunk in ranked_chunks(question, chunks):
            used += len(chunk[1])
            if used > budget:
                break
            if is_right(chunk, file, fragment):
                hits += 1
                break
    return hits
```

`budget.py`:

```python
from chunking import STRATEGIES
from evaluate import found_within
from questions import QUESTIONS

budgets = [400, 800, 1600]
print(f"{'cách chia':16}" + "".join(f"{b:>6}" for b in budgets))
for name in STRATEGIES:
    print(f"{name:16}" + "".join(f"{found_within(name, b):>6}" for b in budgets))
print("trên", len(QUESTIONS), "câu hỏi")
```

```
cách chia          400   800  1600
100 ký tự            5     7    10
200 ký tự           11    13    13
200 + gối 50        14    15    16
400 ký tự           12    13    16
800 ký tự            3    16    16
đoạn văn ≤ 400      14    17    18
theo mục            16    18    18
mục, bỏ tiêu đề     14    16    18
trên 18 câu hỏi
```

Với ngân sách 400 ký tự, đoạn 800 ký tự chỉ trả lời được 3 câu: đa số đoạn của nó không lọt nổi ngân sách. Cắt theo mục được 16 trên 18, cao nhất hoặc bằng cao nhất ở cả ba mức. Đó là kết luận cho **bộ tài liệu này**, vốn có tiêu đề rõ và mục ngắn. Tài liệu của bạn khác thì chạy lại phép đo.

Gối đầu cũng thấy tác dụng: ở cỡ 200, số câu bị đứt giảm từ 4 xuống 1, đổi lại thêm 4 đoạn phải lưu.

## Cùng làm (We Do): tự thêm một cách chia

Thêm "300 + gối 60" vào `STRATEGIES`:

```python
STRATEGIES["300 + gối 60"] = lambda text: by_chars(text, ____, ____)
```

Gợi ý: xem thứ tự tham số của `by_chars`.

Đáp án: `300, 60`. Muốn đo nó thì phải chạy lại `make_vectors.py`, vì đoạn mới chưa có vector.

## Tự làm (You Do)

1. `by_sentences(text, size)`: gộp trọn câu cho tới khi đầy.
2. `lost_fragments(chunks, fragments)`: liệt kê mẩu trả lời bị cách chia làm đứt.
3. `with_sentence_overlap(chunks)`: gối đầu đúng một câu, thay vì một số ký tự.

Lời giải (`exercises.py`, kiểm tra bằng `test_chunking.py`):

```python
"""Solutions for the You Do exercises."""
import re


def by_sentences(text, size):
    """Join whole sentences while the chunk stays within `size` characters."""
    chunks = []
    for sentence in re.split(r"(?<=[.!?])\s+", text.strip()):
        if chunks and len(chunks[-1]) + len(sentence) + 1 <= size:
            chunks[-1] += " " + sentence
        else:
            chunks.append(sentence)
    return chunks


def lost_fragments(chunks, fragments):
    """Fragments that no single chunk holds completely."""
    return [f for f in fragments if not any(f in chunk for chunk in chunks)]


def with_sentence_overlap(chunks):
    """Each chunk after the first starts with the last sentence of the one before."""
    last = [re.split(r"(?<=[.!?])\s+", chunk)[-1] for chunk in chunks]
    return chunks[:1] + [f"{previous} {chunk}" for previous, chunk in zip(last, chunks[1:])]
```

# Lỗi hay gặp

**Gối đầu bằng đúng kích thước đoạn.**

`broken_overlap.py`:

```python
from chunking import by_chars, documents

chunks = by_chars(documents()["giao-hang.md"], size=200, overlap=200)
```

```
Traceback (most recent call last):
  File "broken_overlap.py", line 3, in <module>
    chunks = by_chars(documents()["giao-hang.md"], size=200, overlap=200)
  File "chunking.py", line 14, in by_chars
    return [text[start : start + size] for start in range(0, len(text) - overlap, step)]
                                                    ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: range() arg 3 must not be zero
```

Bước nhảy là `size - overlap` = 0, cửa sổ không tiến được. `overlap` phải nhỏ hơn `size`, thường nhỏ hơn nhiều.

**Bỏ tiêu đề khỏi đoạn** vì "nội dung mới quan trọng":

`misconception_heading.py`:

```python
from chunking import chunks_for
from evaluate import position, ranked_chunks

question = "Trong lúc chờ sửa có máy để xài không?"
fragment = "được mượn máy trong lúc chờ"
for strategy in ["theo mục", "mục, bỏ tiêu đề"]:
    ranked = ranked_chunks(question, chunks_for(strategy))
    print(f"{strategy}: vị trí {position(ranked, 'bao-hanh.md', fragment)}")
```

```
theo mục: vị trí 3
mục, bỏ tiêu đề: vị trí 6
```

Câu hỏi nói về việc chờ sửa; mục chứa đáp án tên "Máy dùng tạm" thuộc tài liệu "Bảo hành". Bỏ tiêu đề thì đoạn mất ngữ cảnh đó và tụt từ vị trí 3 xuống 6. Trên cả bộ, recall@1 giảm từ 0.83 xuống 0.67.

Anthropic đi xa hơn một bước, gọi là **contextual retrieval**: nhờ mô hình viết một đoạn ngữ cảnh ngắn cho từng chunk rồi gắn vào đầu trước khi embedding. Họ báo cáo tỉ lệ tìm trượt top-20 giảm 35% (5.7% xuống 3.7%) trên dữ liệu của họ. Gắn tiêu đề là bản rẻ, không tốn lời gọi nào.

**So recall@k giữa các cỡ đoạn.** `k` đoạn lớn chứa nhiều chữ hơn `k` đoạn nhỏ, nên đoạn lớn được lợi. So ở cùng ngân sách ký tự hoặc token.

**Bộ câu hỏi quá ít.** 18 câu nghĩa là một câu bằng gần 0.06 điểm. Chênh lệch một, hai câu chưa nói lên gì.

# Tóm tắt

- Cắt theo cấu trúc tài liệu trước, theo ký tự sau.
- Gắn tiêu đề vào đoạn; gối đầu để câu trả lời không bị đứt.
- Đo bằng recall@k, MRR, và số câu trả lời được trong một ngân sách cố định.
- Cỡ đoạn tốt nhất phụ thuộc tài liệu và câu hỏi; hãy đo, đừng chép con số.

Bài tiếp theo: `025-rag-citations`, đưa đoạn tìm được vào prompt và trả lời kèm nguồn.
