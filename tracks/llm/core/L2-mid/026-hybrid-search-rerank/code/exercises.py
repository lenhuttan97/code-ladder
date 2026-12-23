"""Solutions for the You Do exercises."""
from collections import Counter


def weighted_rrf(rankings, weights, k=60):
    """RRF where each list has its own weight."""
    total = Counter()
    for ranking, weight in zip(rankings, weights, strict=True):
        for rank, doc in enumerate(ranking, 1):
            total[doc] += weight / (k + rank)
    return [doc for doc, _ in sorted(total.items(), key=lambda item: (-item[1], item[0]))]


def improved_and_worsened(before, after):
    """Query numbers whose right document moved up, and those where it moved down (positions, None = missing)."""
    worst = float("inf")
    pairs = list(enumerate(zip(before, after, strict=True)))
    up = [q for q, (b, a) in pairs if (a or worst) < (b or worst)]
    down = [q for q, (b, a) in pairs if (a or worst) > (b or worst)]
    return up, down


def min_max(scores):
    """Scale scores to 0..1; all zeros when they are all equal."""
    low, high = min(scores), max(scores)
    if high == low:
        return [0.0] * len(scores)
    return [(s - low) / (high - low) for s in scores]
