"""Record the embeddings used by this lesson into vectors.json.

Needs the network, Ollama with nomic-embed-text, and sentence-transformers; run.sh does not call it.
How it was recorded: docker run --rm --network host -v "$PWD:/w" -w /w -e PYTHONDONTWRITEBYTECODE=1 ladder-embed python make_vectors.py
"""
import datetime
import json
import urllib.request

from sentence_transformers import SentenceTransformer

from data import DOCS, QUERIES

E5 = "intfloat/multilingual-e5-small"
E5_REVISION = "614241f622f53c4eeff9890bdc4f31cfecc418b3"
NOMIC = "nomic-embed-text"
OLLAMA = "http://localhost:11434"


def ollama(path, body=None):
    data = json.dumps(body).encode() if body else None
    with urllib.request.urlopen(OLLAMA + path, data, timeout=300) as response:
        return json.load(response)


def nomic(texts):
    return ollama("/api/embed", {"model": NOMIC, "input": texts})["embeddings"]


e5_model = SentenceTransformer(E5, revision=E5_REVISION, device="cpu")


def e5(texts):
    return e5_model.encode(texts, normalize_embeddings=True).tolist()


def record(embed, query_prefix, doc_prefix):
    def rounded(prefix, texts):
        return [[round(x, 4) for x in v] for v in embed([prefix + t for t in texts])]

    return {"docs": rounded(doc_prefix, DOCS), "queries": rounded(query_prefix, QUERIES)}


digest = next(m["digest"] for m in ollama("/api/tags")["models"] if m["name"].startswith(NOMIC))
fixture = {
    "recorded": datetime.date.today().isoformat(),
    "models": {NOMIC: f"ollama digest {digest[:12]}", E5: f"revision {E5_REVISION[:12]}"},
    "sets": {
        "nomic": record(nomic, "search_query: ", "search_document: "),
        "nomic-no-prefix": record(nomic, "", ""),
        "e5": record(e5, "query: ", "passage: "),
        "e5-no-prefix": record(e5, "", ""),
    },
}
with open("vectors.json", "w", encoding="utf-8") as file:
    json.dump(fixture, file, separators=(",", ":"))
print(fixture["recorded"], fixture["models"])
