---
title: "Hybrid search và rerank"
track: llm/core
level: L2
prereqs:
  - tracks/llm/core/L2-mid/025-rag-citations
status: verified
scene3d: null
sources:
  - https://www.anthropic.com/engineering/contextual-retrieval
  - https://sbert.net/examples/cross_encoder/applications/README.html
  - https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1  # reranker nhỏ, huấn luyện trên MS MARCO dịch máy, có tiếng Việt
  - https://huggingface.co/BAAI/bge-reranker-v2-m3  # reranker đa ngôn ngữ
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết BM25 và reciprocal rank fusion (RRF) bằng Python thuần.
2. Giải thích bi-encoder và cross-encoder khác nhau ở đâu.
3. Đo từng cách tìm trên cùng bộ câu hỏi và chọn theo số.
4. Tránh cộng thẳng hai loại điểm khác thang.

# Giải thích

Bài 023 thấy hai cách tìm mạnh ở chỗ khác nhau: từ khóa bắt đúng mã lỗi, vector hiểu cách nói khác. Bài này ghép chúng lại, rồi xếp lại kết quả. Câu hỏi quan trọng: ghép có **thật sự** tốt hơn không?

## BM25

**BM25** là cách chấm điểm từ khóa phổ biến. Một tài liệu được điểm cao khi chứa từ của câu hỏi; từ càng hiếm trong kho thì càng nặng ký; tài liệu dài bị trừ bớt; lặp lại một từ nhiều lần thì lợi ít dần.

## RRF

Điểm BM25 và cosine nằm trên hai thang khác nhau. **Reciprocal rank fusion** bỏ điểm, chỉ dùng **thứ hạng**: mỗi danh sách cho tài liệu `1 / (k + hạng)`, cộng lại. `k = 60` là hằng số thường dùng.

## Bi-encoder và cross-encoder

| | Bi-encoder (`e5`) | Cross-encoder (reranker) |
|---|---|---|
| Đầu vào | một văn bản | **cặp** câu hỏi và tài liệu |
| Đầu ra | vector | một điểm liên quan |
| Tính trước được | có, mỗi tài liệu một lần | không, phải chạy lại cho mỗi câu hỏi |

Cross-encoder đọc hai bên cùng lúc nên thường tinh hơn, nhưng tốn tính toán. Vì vậy quy trình hai bước: tìm nhanh lấy vài chục ứng viên, rồi **rerank** số ít đó.

# Ví dụ

## Ví dụ mẫu (I Do): 32 tài liệu, 26 câu hỏi

`data.py` gồm các câu của bài 022 và 023, thêm 12 câu "gài bẫy" cùng chủ đề. Mỗi câu hỏi có đúng một tài liệu trả lời. `scores.json` chứa vector `e5` và điểm của hai reranker cho mọi cặp, ghi bằng `make_scores.py` ngày 2026-12-23.

`search.py`:

```python
def bm25_scores(query, docs, k1=1.5, b=0.75):
    words = [tokens(d) for d in docs]
    average = sum(map(len, words)) / len(words)
    counts = [Counter(w) for w in words]
    scores = [0.0] * len(docs)
    for term in set(tokens(query)):
        holding = sum(term in c for c in counts)
        if not holding:
            continue
        rarity = math.log(1 + (len(docs) - holding + 0.5) / (holding + 0.5))
        for i, count in enumerate(counts):
            length = k1 * (1 - b + b * len(words[i]) / average)
            scores[i] += rarity * count[term] * (k1 + 1) / (count[term] + length)
    return scores


def rrf(*rankings, k=60):
    """Reciprocal rank fusion: a document earns 1 / (k + rank) from every list that holds it."""
    total = Counter()
    for ranking in rankings:
        for rank, doc in enumerate(ranking, 1):
            total[doc] += 1 / (k + rank)
    return [doc for doc, _ in sorted(total.items(), key=lambda item: (-item[1], item[0]))]


def rerank(q, candidates, model, depth=10):
    """Reorder the first `depth` candidates by cross-encoder score; the rest keep their place."""
    scores = SCORES["rerank"][model][q]
    head = sorted(candidates[:depth], key=lambda i: scores[i], reverse=True)
    return head + candidates[depth:]
```

Chỉ số đo dùng lại từ bài 024 (`measure.py`). Trước hết, một câu cụ thể:

`show_query.py`:

```python
from data import DOCS, QUERIES
from search import hybrid, keyword, vector

q = 12
text, right = QUERIES[q]
print("Hỏi:", text)
print("Đúng:", DOCS[right])
for name, method in [("bm25", keyword), ("vector", vector), ("rrf", hybrid)]:
    ranking = method(q)
    print(f"{name:7} vị trí {ranking.index(right) + 1}, đứng đầu: {DOCS[ranking[0]]}")
```

```
Hỏi: Đi xe đến thì gửi ở đâu?
Đúng: Bãi đỗ xe máy ở tầng hầm, miễn phí cho khách mua hàng.
bm25    vị trí 1, đứng đầu: Bãi đỗ xe máy ở tầng hầm, miễn phí cho khách mua hàng.
vector  vị trí 5, đứng đầu: Phí giao hàng đi tỉnh khác là 35.000 đồng.
rrf     vị trí 2, đứng đầu: Phí giao hàng đi tỉnh khác là 35.000 đồng.
```

BM25 đúng ngay nhờ trùng chữ "xe" và "ở"; tài liệu không có chữ "gửi" mà câu hỏi dùng. Vector đặt đáp án thứ năm. RRF kéo được lên thứ hai, chưa lên đầu.

Giờ đến cả bộ:

`compare.py`:

```python
from data import QUERIES
from measure import mrr, positions, recall_at
from search import hybrid, keyword, rerank, vector

methods = {
    "bm25": keyword,
    "vector": vector,
    "hybrid (rrf)": hybrid,
    "rrf + mminilm": lambda q: rerank(q, hybrid(q), "mminilm"),
    "rrf + bge": lambda q: rerank(q, hybrid(q), "bge"),
}

print(f"{len(QUERIES)} câu hỏi")
print(f"{'cách tìm':14} r@1   r@3   MRR")
for name, method in methods.items():
    found = positions(method)
    print(f"{name:14} {recall_at(found, 1):.2f}  {recall_at(found, 3):.2f}  {mrr(found):.3f}")
```

```
26 câu hỏi
cách tìm       r@1   r@3   MRR
bm25           0.54  0.62  0.613
vector         0.69  0.92  0.792
hybrid (rrf)   0.62  0.81  0.715
rrf + mminilm  0.65  0.73  0.720
rrf + bge      0.85  0.92  0.889
```

Kết quả này đáng đọc chậm:

- **Hybrid kém hơn vector một mình** (MRR 0.715 so với 0.792). BM25 ở đây yếu (mỗi âm tiết tiếng Việt là một từ, không bỏ từ dừng), và RRF cho nó một nửa tiếng nói.
- **Reranker nhỏ `mminilm` không cứu được**: vẫn dưới vector.
- **`bge` mới cải thiện rõ**: recall@1 từ 0.69 lên 0.85.

"Thêm bước thì tốt hơn" là giả thuyết. Đo rồi mới biết. Với tài liệu nhiều mã và tên riêng, BM25 có thể đóng góp nhiều hơn hẳn; bộ này chỉ có vài câu như vậy.

## Rerank bao nhiêu ứng viên?

`depth.py`:

```python
from measure import mrr, positions, recall_at
from search import hybrid, rerank

print("số ứng viên  r@1   r@3   MRR")
for depth in [3, 5, 10, 32]:
    found = positions(lambda q: rerank(q, hybrid(q), "bge", depth))
    print(f"{depth:>11}  {recall_at(found, 1):.2f}  {recall_at(found, 3):.2f}  {mrr(found):.3f}")
```

```
số ứng viên  r@1   r@3   MRR
          3  0.81  0.81  0.837
          5  0.85  0.92  0.889
         10  0.85  0.92  0.889
         32  0.85  1.00  0.917
```

Rerank chỉ đổi thứ tự những gì bước tìm đã đưa lên. Ở mức 10, vài câu có đáp án nằm ngoài danh sách nên không được cứu; rerank cả 32 thì recall@3 đạt 1.00. Kho thật có hàng nghìn tài liệu, không rerank hết được, nên chọn độ sâu theo recall và thời gian chờ.

Cái giá, đo một lần trên CPU của máy viết bài cho 10 cặp ngắn: `mminilm` (117 triệu tham số) khoảng 0.05 giây, `bge` (567 triệu tham số) khoảng 0.5 giây. Máy khác và đoạn dài hơn sẽ ra số khác.

## Cùng làm (We Do): vector rồi rerank

Bỏ BM25 khỏi quy trình:

```python
methods["vector + bge"] = lambda q: rerank(q, ____(q), ____)
```

Gợi ý: hàm nào cho ứng viên, và khóa nào trong `scores.json` là reranker tốt hơn?

Đáp án: `vector`, `"bge"`. Chạy thử và so với `rrf + bge`, đừng đoán.

## Tự làm (You Do)

1. `weighted_rrf(rankings, weights)`: cho vector nặng hơn BM25.
2. `improved_and_worsened(before, after)`: câu nào tốt lên, câu nào tệ đi sau một thay đổi. Trung bình tăng vẫn có thể giấu câu bị hỏng.
3. `min_max(scores)`: đưa điểm về 0 đến 1, chú ý trường hợp mọi điểm bằng nhau.

Lời giải (`exercises.py`, kiểm tra bằng `test_search.py`):

```python
"""Solutions for the You Do exercises."""
from collections import Counter


def weighted_rrf(rankings, weights, k=60):
    """RRF where each list has its own weight."""
    total = Counter()
    for ranking, weight in zip(rankings, weights, strict=True):
        for rank, doc in enumerate(ranking, 1):
            total[doc] += weight / (k + rank)
    return [doc for doc, _ in sorted(total.items(), key=lambda item: (-item[1], item[0]))]


def improved_and_worsened(before, after):
    """Query numbers whose right document moved up, and those where it moved down (positions, None = missing)."""
    worst = float("inf")
    pairs = list(enumerate(zip(before, after, strict=True)))
    up = [q for q, (b, a) in pairs if (a or worst) < (b or worst)]
    down = [q for q, (b, a) in pairs if (a or worst) > (b or worst)]
    return up, down


def min_max(scores):
    """Scale scores to 0..1; all zeros when they are all equal."""
    low, high = min(scores), max(scores)
    if high == low:
        return [0.0] * len(scores)
    return [(s - low) / (high - low) for s in scores]
```

# Lỗi hay gặp

**Cộng thẳng điểm BM25 với cosine.**

`misconception_add_scores.py`:

```python
from data import DOCS, QUERIES
from search import SCORES, bm25_scores

q = 12
text, right = QUERIES[q]
bm25 = bm25_scores(text, DOCS)
cosine = [sum(a * b for a, b in zip(SCORES["queries"][q], d)) for d in SCORES["docs"]]
total = [b + c for b, c in zip(bm25, cosine)]

print(f"bm25   từ {min(bm25):.2f} đến {max(bm25):.2f}")
print(f"cosine từ {min(cosine):.2f} đến {max(cosine):.2f}")
by_bm25 = sorted(range(len(DOCS)), key=bm25.__getitem__, reverse=True)[:5]
by_sum = sorted(range(len(DOCS)), key=total.__getitem__, reverse=True)[:5]
print("5 kết quả đầu của bm25:     ", by_bm25)
print("5 kết quả đầu của tổng điểm:", by_sum)
```

```
bm25   từ 0.00 đến 5.24
cosine từ 0.79 đến 0.83
5 kết quả đầu của bm25:      [12, 22, 10, 1, 3]
5 kết quả đầu của tổng điểm: [12, 22, 10, 1, 3]
```

Cosine chỉ dao động vài phần trăm, BM25 dao động vài đơn vị. Cộng lại thì thứ tự y hệt BM25: phần vector gần như biến mất mà không có lỗi nào. Dùng RRF, hoặc chuẩn hóa rồi mới cộng.

**Gõ sai tên reranker** (hoặc đổi tên model mà quên ghi điểm mới):

`broken_depth.py`:

```python
import sys

from search import hybrid, rerank

sys.tracebacklimit = 0
rerank(0, hybrid(0), "cohere")
```

```
KeyError: 'cohere'
```

**Tưởng reranker tìm được tài liệu.** Nó chỉ sắp lại ứng viên. Đáp án không nằm trong danh sách đưa vào thì không xuất hiện. Đo recall của bước tìm riêng.

**Chọn reranker theo tên "đa ngôn ngữ".** Cả hai model ở trên đều ghi hỗ trợ tiếng Việt, kết quả khác hẳn.

# Tóm tắt

- BM25 khớp chữ, vector khớp nghĩa; RRF gộp theo thứ hạng.
- Gộp không bảo đảm tốt hơn: trên bộ này hybrid thua vector.
- Cross-encoder đọc cặp câu hỏi và tài liệu; dùng để xếp lại số ít ứng viên.
- Đo recall@k, MRR và thời gian trên dữ liệu của bạn.

Bài tiếp theo: `027-mini-project-rag-doc`, ghép cả chuỗi thành một công cụ hỏi đáp.
