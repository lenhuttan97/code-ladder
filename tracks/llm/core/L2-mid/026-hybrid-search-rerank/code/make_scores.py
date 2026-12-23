"""Record e5 vectors and cross-encoder scores for every (query, document) pair into scores.json (needs the network).

docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD:/w" -w /w ladder-embed python make_scores.py
"""
import datetime
import json

from sentence_transformers import CrossEncoder, SentenceTransformer

from data import DOCS, QUERIES

E5 = ("intfloat/multilingual-e5-small", "614241f622f53c4eeff9890bdc4f31cfecc418b3")
RERANKERS = {
    "mminilm": ("cross-encoder/mmarco-mMiniLMv2-L12-H384-v1", "1427fd652930e4ba29e8149678df786c240d8825"),
    "bge": ("BAAI/bge-reranker-v2-m3", "953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e"),
}
queries = [q for q, _ in QUERIES]


def rounded(rows):
    return [[round(float(x), 4) for x in row] for row in rows]


encoder = SentenceTransformer(E5[0], revision=E5[1], device="cpu")
fixture = {
    "recorded": datetime.date.today().isoformat(),
    "models": {"e5": "@".join((E5[0], E5[1][:12]))},
    "docs": rounded(encoder.encode(["passage: " + d for d in DOCS], normalize_embeddings=True)),
    "queries": rounded(encoder.encode(["query: " + q for q in queries], normalize_embeddings=True)),
    "rerank": {},
}
for name, (model, revision) in RERANKERS.items():
    reranker = CrossEncoder(model, revision=revision, device="cpu")
    scores = reranker.predict([(q, d) for q in queries for d in DOCS])
    fixture["rerank"][name] = rounded(scores.reshape(len(queries), len(DOCS)))
    fixture["models"][name] = f"{model}@{revision[:12]}"
with open("scores.json", "w", encoding="utf-8") as file:
    json.dump(fixture, file, separators=(",", ":"))
print(fixture["recorded"], fixture["models"])
