from data import DOCS, QUERIES
from similarity import cosine, load, rank

for name in ["nomic", "e5"]:
    vectors = load(name)
    query = vectors["queries"][10]
    best = rank(query, vectors["docs"])[0]
    print(f"[{name}] {QUERIES[10]}")
    print(f"  đứng đầu: {cosine(query, vectors['docs'][best]):.3f}  {DOCS[best]}")
    print(f"  đúng:     {cosine(query, vectors['docs'][10]):.3f}  {DOCS[10]}")
