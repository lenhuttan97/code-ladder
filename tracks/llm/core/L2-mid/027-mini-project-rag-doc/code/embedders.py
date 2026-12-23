"""An embedder has `passages(texts)` and `query(text)`, returning unit vectors."""
import json
from pathlib import Path

MODEL = "intfloat/multilingual-e5-small"
REVISION = "614241f622f53c4eeff9890bdc4f31cfecc418b3"


class E5Embedder:
    """The real model. Needs sentence-transformers; downloads the weights on first use."""

    def __init__(self):
        from sentence_transformers import SentenceTransformer

        self.model = SentenceTransformer(MODEL, revision=REVISION, device="cpu")

    def _encode(self, texts):
        return [[round(float(x), 4) for x in v] for v in self.model.encode(texts, normalize_embeddings=True)]

    def passages(self, texts):
        return self._encode(["passage: " + t for t in texts])

    def query(self, text):
        return self._encode(["query: " + text])[0]


class RecordedEmbedder:
    """Replays vectors.json, so the lesson runs offline. Unknown text is an error."""

    def __init__(self, path=Path(__file__).with_name("vectors.json")):
        self.vectors = json.loads(path.read_text(encoding="utf-8"))["vectors"]

    def passages(self, texts):
        return [self.vectors["passage: " + t] for t in texts]

    def query(self, text):
        return self.vectors["query: " + text]
