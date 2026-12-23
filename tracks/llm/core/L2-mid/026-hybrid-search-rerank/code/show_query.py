from data import DOCS, QUERIES
from search import hybrid, keyword, vector

q = 12
text, right = QUERIES[q]
print("Hỏi:", text)
print("Đúng:", DOCS[right])
for name, method in [("bm25", keyword), ("vector", vector), ("rrf", hybrid)]:
    ranking = method(q)
    print(f"{name:7} vị trí {ranking.index(right) + 1}, đứng đầu: {DOCS[ranking[0]]}")
