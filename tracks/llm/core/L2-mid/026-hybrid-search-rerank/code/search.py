"""BM25, vector search, reciprocal rank fusion and reranking. Each returns document indexes, best first."""
import json
import math
import re
from collections import Counter
from pathlib import Path

from data import DOCS, QUERIES

SCORES = json.loads(Path(__file__).with_name("scores.json").read_text(encoding="utf-8"))


def tokens(text):
    return re.findall(r"\w+", text.lower())


def best_first(scores):
    return sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)


def bm25_scores(query, docs, k1=1.5, b=0.75):
    words = [tokens(d) for d in docs]
    average = sum(map(len, words)) / len(words)
    counts = [Counter(w) for w in words]
    scores = [0.0] * len(docs)
    for term in set(tokens(query)):
        holding = sum(term in c for c in counts)
        if not holding:
            continue
        rarity = math.log(1 + (len(docs) - holding + 0.5) / (holding + 0.5))
        for i, count in enumerate(counts):
            length = k1 * (1 - b + b * len(words[i]) / average)
            scores[i] += rarity * count[term] * (k1 + 1) / (count[term] + length)
    return scores


def keyword(q):
    """Only documents that share a word with query number q."""
    scores = bm25_scores(QUERIES[q][0], DOCS)
    return [i for i in best_first(scores) if scores[i] > 0]


def vector(q):
    query = SCORES["queries"][q]
    return best_first([sum(a * b for a, b in zip(query, d, strict=True)) for d in SCORES["docs"]])


def rrf(*rankings, k=60):
    """Reciprocal rank fusion: a document earns 1 / (k + rank) from every list that holds it."""
    total = Counter()
    for ranking in rankings:
        for rank, doc in enumerate(ranking, 1):
            total[doc] += 1 / (k + rank)
    return [doc for doc, _ in sorted(total.items(), key=lambda item: (-item[1], item[0]))]


def hybrid(q):
    return rrf(keyword(q), vector(q))


def rerank(q, candidates, model, depth=10):
    """Reorder the first `depth` candidates by cross-encoder score; the rest keep their place."""
    scores = SCORES["rerank"][model][q]
    head = sorted(candidates[:depth], key=lambda i: scores[i], reverse=True)
    return head + candidates[depth:]
