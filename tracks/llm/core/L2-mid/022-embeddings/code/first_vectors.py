from data import DOCS, QUERIES
from similarity import cosine, load

e5 = load("e5")
query = e5["queries"][0]

print("Câu hỏi:", QUERIES[0])
print("Số chiều:", len(query))
print("3 số đầu:", query[:3])
for i in (0, 1, 3):
    print(f"{cosine(query, e5['docs'][i]):.3f}  {DOCS[i]}")
