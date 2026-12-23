import pytest

from data import CODE_QUERIES, DOCS
from db import VECTORS, connect, keyword_search, semantic_search
from exercises import search_in_topic, search_with_similarity, similar_documents, within


@pytest.fixture(scope="module")
def conn():
    with connect() as connection:
        yield connection


def test_semantic_search_is_sorted_by_distance(conn):
    distances = [d for _, d, _ in semantic_search(conn, VECTORS["queries"][0], limit=5)]
    assert distances == sorted(distances)


def test_a_document_is_its_own_nearest(conn):
    assert semantic_search(conn, VECTORS["docs"][7], limit=1)[0][0] == 7


def test_keyword_search_finds_exact_codes(conn):
    for code, right in CODE_QUERIES:
        assert keyword_search(conn, code)[0][0] == right


def test_keyword_search_without_shared_words_is_empty(conn):
    assert keyword_search(conn, "zzz") == []


def test_search_in_topic_only_returns_that_topic(conn):
    rows = search_in_topic(conn, VECTORS["queries"][0], "shipping")
    assert rows and all(DOCS[i][0] == "shipping" for i, _ in rows)


def test_similar_documents_excludes_itself(conn):
    assert 3 not in similar_documents(conn, 3)
    assert len(similar_documents(conn, 3)) == 3


def test_within(conn):
    assert within(conn, VECTORS["docs"][2], 0.0001) == [2]
    assert within(conn, VECTORS["docs"][2], -1) == []


def test_similarity_is_one_minus_distance(conn):
    rows = search_with_similarity(conn, VECTORS["docs"][4])
    assert rows[0] == (4, pytest.approx(1, abs=1e-3))
    assert [s for _, s in rows] == sorted((s for _, s in rows), reverse=True)
