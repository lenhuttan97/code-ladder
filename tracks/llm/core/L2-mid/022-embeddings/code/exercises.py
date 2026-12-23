"""Solutions for the You Do exercises."""
from similarity import cosine, rank


def top_k(query, docs, k):
    """The k best (index, score) pairs, best first."""
    return [(i, cosine(query, docs[i])) for i in rank(query, docs)[:k]]


def hit_rate(positions, k):
    """Share of queries whose right document is in the first k results."""
    return sum(p <= k for p in positions) / len(positions)


def mean_reciprocal_rank(positions):
    return sum(1 / p for p in positions) / len(positions)


def closest_pair(docs):
    """Indexes of the two most similar documents."""
    pairs = [(i, j) for i in range(len(docs)) for j in range(i + 1, len(docs))]
    return max(pairs, key=lambda p: cosine(docs[p[0]], docs[p[1]]))
