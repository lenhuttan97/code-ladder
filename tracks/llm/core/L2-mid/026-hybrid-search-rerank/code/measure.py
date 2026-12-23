"""recall@k and MRR over all queries. `method` maps a query number to a ranking."""
from data import QUERIES


def positions(method):
    found = []
    for q, (_, right) in enumerate(QUERIES):
        ranking = method(q)
        found.append(ranking.index(right) + 1 if right in ranking else None)
    return found


def recall_at(found, k):
    return sum(p is not None and p <= k for p in found) / len(found)


def mrr(found):
    return sum(1 / p for p in found if p) / len(found)
