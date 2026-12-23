"""Record the e5 vectors used by this lesson into vectors.json (needs the network; run.sh does not call it).

docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD:/w" -w /w ladder-embed python make_vectors.py
"""
import datetime
import json

from sentence_transformers import SentenceTransformer

from data import CODE_QUERIES, DOCS, QUERIES

MODEL = "intfloat/multilingual-e5-small"
REVISION = "614241f622f53c4eeff9890bdc4f31cfecc418b3"
model = SentenceTransformer(MODEL, revision=REVISION, device="cpu")


def embed(prefix, texts):
    vectors = model.encode([prefix + t for t in texts], normalize_embeddings=True)
    return [[round(float(x), 4) for x in v] for v in vectors]


fixture = {
    "recorded": datetime.date.today().isoformat(),
    "model": f"{MODEL}@{REVISION[:12]}",
    "docs": embed("passage: ", [text for _, text in DOCS]),
    "queries": embed("query: ", QUERIES),
    "code_queries": embed("query: ", [q for q, _ in CODE_QUERIES]),
}
with open("vectors.json", "w", encoding="utf-8") as file:
    json.dump(fixture, file, separators=(",", ":"))
print(fixture["recorded"], fixture["model"])
