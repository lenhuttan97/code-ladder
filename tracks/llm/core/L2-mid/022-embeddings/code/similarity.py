"""Cosine similarity and ranking, in plain Python."""
import json
import math
from pathlib import Path


def load(name):
    """Return {"docs": [...], "queries": [...]} recorded for one model setup."""
    path = Path(__file__).with_name("vectors.json")
    return json.loads(path.read_text(encoding="utf-8"))["sets"][name]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cosine(a, b):
    return dot(a, b) / math.sqrt(dot(a, a) * dot(b, b))


def rank(query, docs):
    """Indexes of docs, most similar first."""
    return sorted(range(len(docs)), key=lambda i: cosine(query, docs[i]), reverse=True)


def positions(vectors):
    """1-based position of the right document for each query."""
    return [rank(q, vectors["docs"]).index(i) + 1 for i, q in enumerate(vectors["queries"])]
