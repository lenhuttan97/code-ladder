"""Retrieval over one strategy, scored against QUESTIONS."""
import json
from pathlib import Path

from chunking import chunks_for
from questions import QUESTIONS

VECTORS = json.loads(Path(__file__).with_name("vectors.json").read_text(encoding="utf-8"))["vectors"]


def normalize(text):
    return " ".join(text.split())


def ranked_chunks(question, chunks):
    """Chunks sorted by cosine similarity (the recorded vectors have length 1)."""
    query = VECTORS["query: " + question]

    def score(item):
        return sum(x * y for x, y in zip(query, VECTORS["passage: " + item[1]], strict=True))

    return sorted(chunks, key=score, reverse=True)


def is_right(chunk, file, fragment):
    return chunk[0] == file and normalize(fragment) in normalize(chunk[1])


def position(ranked, file, fragment):
    """1-based position of the first right chunk, or None if no chunk holds the answer."""
    return next((i for i, chunk in enumerate(ranked, 1) if is_right(chunk, file, fragment)), None)


def positions(strategy):
    chunks = chunks_for(strategy)
    return [position(ranked_chunks(q, chunks), file, fragment) for q, file, fragment in QUESTIONS]


def recall_at(found, k):
    return sum(p is not None and p <= k for p in found) / len(found)


def mrr(found):
    return sum(1 / p for p in found if p) / len(found)


def found_within(strategy, budget):
    """Questions answered when top chunks are added until the next one would pass `budget` characters."""
    chunks = chunks_for(strategy)
    hits = 0
    for question, file, fragment in QUESTIONS:
        used = 0
        for chunk in ranked_chunks(question, chunks):
            used += len(chunk[1])
            if used > budget:
                break
            if is_right(chunk, file, fragment):
                hits += 1
                break
    return hits
