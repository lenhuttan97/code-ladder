from chunking import STRATEGIES, chunks_for
from evaluate import mrr, positions, recall_at

print(f"{'cách chia':16} {'đoạn':>4} {'dài TB':>6} {'đứt':>3}  r@1   r@3   MRR")
for name in STRATEGIES:
    chunks = chunks_for(name)
    found = positions(name)
    length = sum(len(chunk) for _, chunk in chunks) // len(chunks)
    print(f"{name:16} {len(chunks):>4} {length:>6} {found.count(None):>3}"
          f"  {recall_at(found, 1):.2f}  {recall_at(found, 3):.2f}  {mrr(found):.2f}")
