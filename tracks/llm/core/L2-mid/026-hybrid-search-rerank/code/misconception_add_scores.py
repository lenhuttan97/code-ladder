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
