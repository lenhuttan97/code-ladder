from costs import monthly, tokens
from policy import QUESTIONS, SECTIONS
from retrieval import recall_at

for k in (1, 3, 5):
    print(f"keyword search: right section in the top {k}: {recall_at(k, QUESTIONS, SECTIONS):.0%}")

whole = tokens("\n".join(SECTIONS.values()))
print(f"policy: {len(SECTIONS)} sections, about {whole} tokens")
for size, label in ((1, "this policy"), (100, "100 times longer")):
    document = whole * size
    top3 = whole * 3 // len(SECTIONS)
    everything = monthly(100_000, document + 50, 100)
    cached = monthly(100_000, document + 50, 100, cached_tokens=document)
    rag = monthly(100_000, top3 + 50, 100)
    print(f"{label:17} 100k questions/month: whole ${everything:.2f}, whole+cache ${cached:.2f}, RAG ${rag:.2f}")
