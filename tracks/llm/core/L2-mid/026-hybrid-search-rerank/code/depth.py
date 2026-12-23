from measure import mrr, positions, recall_at
from search import hybrid, rerank

print("số ứng viên  r@1   r@3   MRR")
for depth in [3, 5, 10, 32]:
    found = positions(lambda q: rerank(q, hybrid(q), "bge", depth))
    print(f"{depth:>11}  {recall_at(found, 1):.2f}  {recall_at(found, 3):.2f}  {mrr(found):.3f}")
