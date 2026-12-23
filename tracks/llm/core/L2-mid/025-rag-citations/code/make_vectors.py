"""Record the e5 vectors into vectors.json (needs the network; run.sh does not call it).

docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD:/w" -w /w ladder-embed python make_vectors.py
"""
import datetime
import json

from sentence_transformers import SentenceTransformer

from questions import ANSWERABLE, UNANSWERABLE
from retrieve import chunks, passage

MODEL = "intfloat/multilingual-e5-small"
REVISION = "614241f622f53c4eeff9890bdc4f31cfecc418b3"

texts = ["query: " + q for q in [q for q, _ in ANSWERABLE] + UNANSWERABLE] + [passage(c) for c in chunks()]
model = SentenceTransformer(MODEL, revision=REVISION, device="cpu")
encoded = model.encode(texts, normalize_embeddings=True)
fixture = {
    "recorded": datetime.date.today().isoformat(),
    "model": f"{MODEL}@{REVISION[:12]}",
    "vectors": {t: [round(float(x), 4) for x in v] for t, v in zip(texts, encoded)},
}
with open("vectors.json", "w", encoding="utf-8") as file:
    json.dump(fixture, file, ensure_ascii=False, separators=(",", ":"))
print(fixture["recorded"], len(texts), "texts")
