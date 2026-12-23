from similarity import cosine, load

vectors = load("e5")
right, wrong = [], []
for i, query in enumerate(vectors["queries"]):
    for j, document in enumerate(vectors["docs"]):
        (right if i == j else wrong).append(cosine(query, document))

print(f"cặp đúng: {min(right):.3f} đến {max(right):.3f}")
print(f"cặp sai:  {min(wrong):.3f} đến {max(wrong):.3f}")
print("cặp sai vượt ngưỡng 0.8:", sum(s > 0.8 for s in wrong), "trên", len(wrong))
