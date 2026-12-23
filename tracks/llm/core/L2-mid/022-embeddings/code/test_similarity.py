import pytest

from data import DOCS, QUERIES
from exercises import closest_pair, hit_rate, mean_reciprocal_rank, top_k
from similarity import cosine, load, positions, rank


def test_cosine_ignores_length():
    assert cosine([1, 2], [10, 20]) == pytest.approx(1)
    assert cosine([1, 0], [0, 1]) == 0


def test_rank_puts_the_closest_first():
    assert rank([1, 0], [[0, 1], [1, 1], [2, 0]]) == [2, 1, 0]


def test_top_k():
    best = top_k([1, 0], [[0, 1], [2, 0], [1, 1]], 2)
    assert [i for i, _ in best] == [1, 2]
    assert best[0][1] == pytest.approx(1)


def test_metrics():
    assert hit_rate([1, 2, 4, 9], 1) == 0.25
    assert hit_rate([1, 2, 4, 9], 4) == 0.75
    assert mean_reciprocal_rank([1, 2, 4]) == pytest.approx((1 + 0.5 + 0.25) / 3)


def test_closest_pair():
    assert closest_pair([[1, 0], [0, 1], [1, 0.1]]) == (0, 2)


def test_fixture_matches_the_data():
    for name in ["nomic", "nomic-no-prefix", "e5", "e5-no-prefix"]:
        vectors = load(name)
        assert (len(vectors["docs"]), len(vectors["queries"])) == (len(DOCS), len(QUERIES))


def test_multilingual_model_wins_on_this_vietnamese_set():
    e5, nomic = positions(load("e5")), positions(load("nomic"))
    assert hit_rate(e5, 1) > hit_rate(nomic, 1)
