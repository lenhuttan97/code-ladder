"""Record every vector the lesson needs into vectors.json (needs the network; run.sh does not call it).

docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD:/w" -w /w ladder-embed python record_vectors.py
"""
import datetime
import json

from chunks import load_chunks
from embedders import MODEL, REVISION, E5Embedder
from eval_set import EVAL_SET

texts = [c.text for c in load_chunks("docs")]
texts.append("Thư viện lớp học > Gia hạn\nBạn được gia hạn hai lần, mỗi lần thêm 7 ngày.")
questions = [q for q, _, _ in EVAL_SET]

embedder = E5Embedder()
vectors = {"passage: " + t: v for t, v in zip(texts, embedder.passages(texts))}
vectors |= {"query: " + q: embedder.query(q) for q in questions}
fixture = {"recorded": datetime.date.today().isoformat(), "model": f"{MODEL}@{REVISION[:12]}", "vectors": vectors}
with open("vectors.json", "w", encoding="utf-8") as file:
    json.dump(fixture, file, ensure_ascii=False, separators=(",", ":"))
print(fixture["recorded"], len(vectors), "vectors")
