import pytest

from data import DOCS, QUERIES
from exercises import improved_and_worsened, min_max, weighted_rrf
from measure import mrr, positions, recall_at
from search import SCORES, bm25_scores, hybrid, keyword, rerank, rrf, vector


def test_bm25_prefers_the_rare_word():
    scores = bm25_scores("a z", ["a a a", "a z", "a b"])
    assert max(range(3), key=scores.__getitem__) == 1


def test_bm25_gives_nothing_for_unknown_words():
    assert bm25_scores("q", ["a", "b"]) == [0.0, 0.0]


def test_rrf_rewards_documents_in_both_lists():
    assert rrf([1, 2], [2, 3]) == [2, 1, 3]


def test_rerank_keeps_the_same_documents():
    assert sorted(rerank(0, vector(0), "bge", 5)) == sorted(vector(0))
    assert rerank(0, vector(0), "bge", 5)[5:] == vector(0)[5:]


def test_scores_cover_every_pair():
    assert len(SCORES["docs"]) == len(DOCS)
    for table in SCORES["rerank"].values():
        assert len(table) == len(QUERIES) and all(len(row) == len(DOCS) for row in table)


def test_claims_made_in_the_lesson():
    score = lambda method: mrr(positions(method))
    assert score(hybrid) < score(vector)
    assert score(lambda q: rerank(q, hybrid(q), "bge")) > score(vector)
    assert score(lambda q: rerank(q, hybrid(q), "mminilm")) < score(vector)
    assert recall_at(positions(lambda q: rerank(q, hybrid(q), "bge", 32)), 3) == 1


def test_weighted_rrf():
    assert weighted_rrf([[1, 2], [2, 1]], [2, 1]) == [1, 2]
    assert weighted_rrf([keyword(0), vector(0)], [1, 1]) == hybrid(0)


def test_improved_and_worsened():
    assert improved_and_worsened([3, 1, None, 2], [1, 2, 5, 2]) == ([0, 2], [1])


def test_min_max():
    assert min_max([2, 4, 3]) == [0, 1, 0.5]
    assert min_max([5, 5]) == [0, 0]
