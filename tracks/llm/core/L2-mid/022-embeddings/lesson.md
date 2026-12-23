---
title: "Embedding: biến câu thành vector và đo độ giống"
track: llm/core
level: L2
prereqs:
  - tracks/llm/core/L1-junior/021-mini-project-chatbot
status: verified
scene3d: null
sources:
  - https://sbert.net/
  - https://platform.claude.com/docs/en/build-with-claude/embeddings
  - https://sbert.net/docs/sentence_transformers/usage/semantic_textual_similarity.html  # similarity và cosine trong Sentence Transformers
  - https://docs.ollama.com/capabilities/embeddings  # API /api/embed
  - https://huggingface.co/nomic-ai/nomic-embed-text-v1.5  # tiền tố search_query và search_document
  - https://huggingface.co/intfloat/multilingual-e5-small  # tiền tố query và passage, hỗ trợ tiếng Việt
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Giải thích embedding là gì và vì sao hai câu khác chữ vẫn có thể gần nhau.
2. Viết hàm cosine và xếp hạng tài liệu theo độ giống bằng Python thuần.
3. So hai mô hình embedding trên một bộ câu tiếng Việt có đáp án.
4. Tránh ba lỗi: trộn vector của hai mô hình, đặt ngưỡng điểm theo cảm tính, bỏ tiền tố mà mô hình yêu cầu.

# Giải thích

Bài 021 ghép một chatbot gọi mô hình để **viết** câu trả lời. Muốn chatbot trả lời theo tài liệu của bạn, trước hết phải tìm ra đoạn nào liên quan tới câu hỏi. Tìm theo từ khóa trượt ngay khi người hỏi dùng chữ khác: "quên pass" không chung chữ nào với "Đổi mật khẩu".

## Embedding

**Embedding** là một dãy số (vector) mà một mô hình tạo ra từ một đoạn văn bản. Mô hình được huấn luyện để văn bản gần nghĩa cho ra vector gần nhau. Mỗi số riêng lẻ không có ý nghĩa đọc được; chỉ vị trí tương đối giữa các vector mới dùng được.

```text
"Tôi quên pass thì làm sao?"  --mô hình-->  [0.05, -0.04, 0.01, ... 384 số]
```

Mô hình embedding khác mô hình chat: nó không sinh chữ. Anthropic không có mô hình embedding riêng; tài liệu của họ giới thiệu một nhà cung cấp ngoài. Bài này dùng hai mô hình mở chạy trên máy:

| Tên trong bài | Mô hình | Số chiều | Ghi chú |
|---|---|---|---|
| `nomic` | `nomic-embed-text` v1.5, qua Ollama | 768 | thẻ mô hình ghi ngôn ngữ: tiếng Anh |
| `e5` | `intfloat/multilingual-e5-small`, qua Sentence Transformers | 384 | đa ngôn ngữ, có tiếng Việt |

## Cosine similarity

**Cosine similarity** đo góc giữa hai vector: cùng hướng thì bằng 1, vuông góc thì bằng 0. Công thức là tích vô hướng chia cho tích độ dài.

```text
cosine(a, b) = (a · b) / (|a| × |b|)
```

Chia cho độ dài để một vector dài không thắng chỉ vì nó dài.

## Vector đến từ đâu trong bài này

`make_vectors.py` đã gọi hai mô hình thật và ghi vector vào `vectors.json` ngày 2026-12-23. Các file còn lại chỉ đọc file đó, nên chạy không cần mạng và luôn ra cùng kết quả. Muốn ghi lại thì xem dòng lệnh ở đầu file:

```python
def ollama(path, body=None):
    data = json.dumps(body).encode() if body else None
    with urllib.request.urlopen(OLLAMA + path, data, timeout=300) as response:
        return json.load(response)


def nomic(texts):
    return ollama("/api/embed", {"model": NOMIC, "input": texts})["embeddings"]


def record(embed, query_prefix, doc_prefix):
    def rounded(prefix, texts):
        return [[round(x, 4) for x in v] for v in embed([prefix + t for t in texts])]

    return {"docs": rounded(doc_prefix, DOCS), "queries": rounded(query_prefix, QUERIES)}
```

# Ví dụ

## Ví dụ mẫu (I Do): tìm câu trả lời cho "quên pass"

Bộ dữ liệu có 16 câu trong `DOCS` và 16 câu hỏi trong `QUERIES`; câu hỏi thứ `i` được trả lời bởi câu thứ `i`. Câu hỏi cố ý dùng chữ khác tài liệu. Đây là `data.py` (rút gọn hai danh sách):

```python
DOCS = [
    "Đổi mật khẩu trong mục Cài đặt, phần Bảo mật.",
    "Đơn hàng được hoàn tiền sau 5 đến 7 ngày làm việc.",
    # ... 14 câu nữa
]
QUERIES = [
    "Tôi quên pass thì làm sao?",
    "Bao lâu thì tiền về lại tài khoản của tôi?",
    # ... 14 câu nữa
]
```

Bước 1: viết phép đo. `strict=True` làm `zip` báo lỗi khi hai vector khác độ dài.

`similarity.py`:

```python
def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cosine(a, b):
    return dot(a, b) / math.sqrt(dot(a, a) * dot(b, b))


def rank(query, docs):
    """Indexes of docs, most similar first."""
    return sorted(range(len(docs)), key=lambda i: cosine(query, docs[i]), reverse=True)
```

Vì sao cần chia cho độ dài? `toy.py` so tích vô hướng với cosine trên vector hai chiều:

```python
from similarity import cosine, dot

food = [0.9, 0.1]
recipe = [0.8, 0.2]
long_report = [3.0, 4.0]

for name, vector in [("recipe", recipe), ("long_report", long_report)]:
    print(f"{name:12} dot={dot(food, vector):.2f}  cosine={cosine(food, vector):.3f}")
```

```
recipe       dot=0.74  cosine=0.991
long_report  dot=3.10  cosine=0.685
```

Theo tích vô hướng, `long_report` thắng chỉ vì số to. Cosine chọn `recipe`, vector cùng hướng.

Bước 2: đo trên vector thật.

`first_vectors.py`:

```python
from data import DOCS, QUERIES
from similarity import cosine, load

e5 = load("e5")
query = e5["queries"][0]

print("Câu hỏi:", QUERIES[0])
print("Số chiều:", len(query))
print("3 số đầu:", query[:3])
for i in (0, 1, 3):
    print(f"{cosine(query, e5['docs'][i]):.3f}  {DOCS[i]}")
```

```
Câu hỏi: Tôi quên pass thì làm sao?
Số chiều: 384
3 số đầu: [0.0509, -0.0446, 0.0081]
0.830  Đổi mật khẩu trong mục Cài đặt, phần Bảo mật.
0.798  Đơn hàng được hoàn tiền sau 5 đến 7 ngày làm việc.
0.781  Cửa hàng mở cửa từ 8 giờ sáng đến 9 giờ tối.
```

Trong ba câu này, câu về mật khẩu đứng cao nhất, dù không chung từ nào với câu hỏi. Trên cả 16 câu thì nó chỉ đứng thứ hai, sau câu về xóa tài khoản. Để ý hai câu không liên quan vẫn được gần 0.8: điểm số chỉ để **xếp hạng**, chưa nói được "liên quan" hay không.

## So hai mô hình

Một ví dụ đúng chưa nói lên gì. Ta đếm trên cả 16 câu hỏi: tài liệu đúng đứng đầu (top-1) hoặc nằm trong ba kết quả đầu (top-3) bao nhiêu lần.

`similarity.py`:

```python
def positions(vectors):
    """1-based position of the right document for each query."""
    return [rank(q, vectors["docs"]).index(i) + 1 for i, q in enumerate(vectors["queries"])]
```

`compare.py`:

```python
from similarity import load, positions

print(f"{'model':16} top-1  top-3")
for name in ["nomic", "e5"]:
    found = positions(load(name))
    top1 = sum(p <= 1 for p in found)
    top3 = sum(p <= 3 for p in found)
    print(f"{name:16} {top1:>2}/{len(found)}  {top3:>2}/{len(found)}")
```

```
model            top-1  top-3
nomic             4/16   8/16
e5               12/16  15/16
```

Trên bộ này, `e5` tìm đúng 12 trên 16 câu ngay vị trí đầu, `nomic` chỉ 4. Một lý do có thể: thẻ mô hình của `nomic-embed-text` chỉ ghi tiếng Anh. Đây là 16 câu ngắn do người viết bài tự soạn, nên kết luận chỉ là "với tiếng Việt, phải đo trước khi chọn", không phải bảng xếp hạng mô hình.

`e5` cũng không hoàn hảo. `inspect_miss.py` in ra câu nó trượt xa nhất:

```
[nomic] Công ty cần chứng từ mua hàng thì lấy ở đâu?
  đứng đầu: 0.722  Chúng tôi chấp nhận thẻ ngân hàng và ví điện tử.
  đúng:     0.633  Hóa đơn điện tử được gửi vào email đăng ký.
[e5] Công ty cần chứng từ mua hàng thì lấy ở đâu?
  đứng đầu: 0.835  Đơn hàng được hoàn tiền sau 5 đến 7 ngày làm việc.
  đúng:     0.803  Hóa đơn điện tử được gửi vào email đăng ký.
```

"Chứng từ mua hàng" và "hóa đơn" là một thứ, nhưng cả hai mô hình đều chọn một câu khác cùng chủ đề mua bán. Embedding bắt được chủ đề tốt hơn là bắt đúng ý hỏi. Bài 026 xử lý loại lỗi này bằng tìm kết hợp và xếp lại.

## Cùng làm (We Do): in điểm của ba kết quả đầu

```python
query = e5["queries"][4]
for i in rank(query, e5["docs"])[:____]:
    print(f"{____(query, e5['docs'][i]):.3f}  {DOCS[i]}")
```

Gợi ý: chỗ trống thứ nhất là số kết quả muốn giữ; chỗ thứ hai là hàm đo độ giống.

Đáp án: `3` và `cosine`. `rank` chỉ trả về chỉ số, nên điểm phải tính lại để in.

## Tự làm (You Do)

1. `top_k(query, docs, k)`: trả về `k` cặp (chỉ số, điểm), tốt nhất trước.
2. `hit_rate(positions, k)`: tỉ lệ câu hỏi có tài liệu đúng trong `k` kết quả đầu.
3. `mean_reciprocal_rank(positions)`: trung bình của `1 / vị trí`. Đúng ngay đầu được 1, đứng thứ hai được 0.5.
4. `closest_pair(docs)`: hai tài liệu giống nhau nhất trong kho.

Lời giải (`exercises.py`, kiểm tra bằng `test_similarity.py`):

```python
"""Solutions for the You Do exercises."""
from similarity import cosine, rank


def top_k(query, docs, k):
    """The k best (index, score) pairs, best first."""
    return [(i, cosine(query, docs[i])) for i in rank(query, docs)[:k]]


def hit_rate(positions, k):
    """Share of queries whose right document is in the first k results."""
    return sum(p <= k for p in positions) / len(positions)


def mean_reciprocal_rank(positions):
    return sum(1 / p for p in positions) / len(positions)


def closest_pair(docs):
    """Indexes of the two most similar documents."""
    pairs = [(i, j) for i in range(len(docs)) for j in range(i + 1, len(docs))]
    return max(pairs, key=lambda p: cosine(docs[p[0]], docs[p[1]]))
```

Với hàm ở bài 3, `nomic` đạt khoảng 0.42 và `e5` khoảng 0.84 trên bộ này.

# Lỗi hay gặp

**Trộn vector của hai mô hình.** Tài liệu được embedding bằng `nomic`, câu hỏi bằng `e5`:

`broken_mixed_models.py`:

```python
from similarity import cosine, load

query = load("e5")["queries"][0]
document = load("nomic")["docs"][0]
print(cosine(query, document))
```

```
Traceback (most recent call last):
  File "broken_mixed_models.py", line 5, in <module>
    print(cosine(query, document))
          ~~~~~~^^^^^^^^^^^^^^^^^
  File "similarity.py", line 18, in cosine
    return dot(a, b) / math.sqrt(dot(a, a) * dot(b, b))
           ~~~^^^^^^
  File "similarity.py", line 14, in dot
    return sum(x * y for x, y in zip(a, b, strict=True))
  File "similarity.py", line 14, in <genexpr>
    return sum(x * y for x, y in zip(a, b, strict=True))
                                 ~~~^^^^^^^^^^^^^^^^^^^
ValueError: zip() argument 2 is longer than argument 1
```

Ở đây số chiều khác nhau nên lỗi lộ ra. Nếu hai mô hình cùng số chiều, code vẫn chạy và trả điểm vô nghĩa, vì mỗi mô hình có không gian riêng. Đổi mô hình thì phải embedding lại **toàn bộ** tài liệu, và nên lưu tên mô hình cạnh vector.

**Đặt ngưỡng theo cảm tính** ("trên 0.8 là liên quan"):

`misconception_threshold.py`:

```python
from similarity import cosine, load

vectors = load("e5")
right, wrong = [], []
for i, query in enumerate(vectors["queries"]):
    for j, document in enumerate(vectors["docs"]):
        (right if i == j else wrong).append(cosine(query, document))

print(f"cặp đúng: {min(right):.3f} đến {max(right):.3f}")
print(f"cặp sai:  {min(wrong):.3f} đến {max(wrong):.3f}")
print("cặp sai vượt ngưỡng 0.8:", sum(s > 0.8 for s in wrong), "trên", len(wrong))
```

```
cặp đúng: 0.803 đến 0.873
cặp sai:  0.759 đến 0.856
cặp sai vượt ngưỡng 0.8: 175 trên 240
```

Khoảng điểm của cặp đúng và cặp sai chồng lên nhau. 175 trong 240 cặp sai vượt 0.8. Nếu cần ngưỡng, đo nó trên dữ liệu có nhãn của chính mô hình bạn dùng; con số của mô hình khác không dùng lại được.

**Bỏ tiền tố.** Thẻ mô hình của `e5` yêu cầu `query: ` và `passage: `; `nomic` yêu cầu `search_query: ` và `search_document: `. Quên thì không có lỗi nào hiện ra:

`misconception_prefix.py`:

```python
from similarity import load, positions

for name in ["e5", "e5-no-prefix", "nomic", "nomic-no-prefix"]:
    found = positions(load(name))
    top1 = sum(p == 1 for p in found)
    top3 = sum(p <= 3 for p in found)
    print(f"{name:16} top-1 {top1:>2}/16  top-3 {top3:>2}/16")
```

```
e5               top-1 12/16  top-3 15/16
e5-no-prefix     top-1 12/16  top-3 14/16
nomic            top-1  4/16  top-3  8/16
nomic-no-prefix  top-1  4/16  top-3  6/16
```

Ở bộ này top-1 không đổi, top-3 giảm một câu với `e5` và hai câu với `nomic`. Chênh lệch một, hai câu trên 16 là nhỏ, nên đừng đọc nó như một con số chung. Điều chắc chắn: thẻ mô hình nói phải dùng, và chỉ phép đo mới cho bạn biết khi quên mất.

# Tóm tắt

- Embedding đổi văn bản thành vector; gần nghĩa thì gần nhau.
- Cosine bỏ qua độ dài, chỉ so hướng. Điểm dùng để xếp hạng.
- Câu hỏi và tài liệu phải cùng một mô hình, đúng tiền tố.
- Chọn mô hình bằng phép đo trên câu tiếng Việt có đáp án: top-k, MRR.

Bài tiếp theo: `023-semantic-search`, lưu vector trong PostgreSQL bằng pgvector và so với tìm theo từ khóa.
