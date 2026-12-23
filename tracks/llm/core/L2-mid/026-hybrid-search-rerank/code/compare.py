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
