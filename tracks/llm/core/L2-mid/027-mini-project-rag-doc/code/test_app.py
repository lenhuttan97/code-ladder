import anthropic
import psycopg
import pytest

from app import Assistant
from chunks import Chunk, load_chunks
from embedders import RecordedEmbedder
from eval_answers import grade
from eval_set import EVAL_SET
from exercises import format_reply, recall_by_file, regressions
from fake_claude import FakeClaude
from prompt import REFUSAL, cited_sources
from store import Store

HITS = [("a.md#A", "x"), ("b.md#B", "y")]


@pytest.fixture
def store():
    with psycopg.connect(autocommit=True) as conn:
        yield Store(conn, "under_test")
        conn.execute("DROP TABLE under_test")


def test_every_expected_source_exists():
    sources = {c.source for c in load_chunks("docs")}
    assert all(source in sources for _, source, _ in EVAL_SET if source)


def test_sync_embeds_only_what_changed(store):
    embedder = RecordedEmbedder()
    chunks = load_chunks("docs")
    assert store.sync(chunks, embedder) == (len(chunks), 0)
    assert store.sync(chunks, embedder) == (0, 0)
    assert store.sync(chunks[1:], embedder) == (0, 1)


def test_search_returns_k_nearest(store):
    embedder = RecordedEmbedder()
    store.sync(load_chunks("docs"), embedder)
    hits = store.search(embedder.query("Trả trễ bị phạt bao nhiêu?"), k=2)
    assert len(hits) == 2 and hits[0][0] == "borrowing.md#Trả muộn"


def test_failed_sync_leaves_the_table_unchanged(store):
    embedder = RecordedEmbedder()
    store.sync(load_chunks("docs"), embedder)
    with pytest.raises(KeyError):
        store.sync([Chunk("new.md#X", "not recorded")], embedder)
    assert len(store.search(embedder.query(EVAL_SET[0][0]), k=50)) == len(load_chunks("docs"))


def test_assistant_sends_the_retrieved_chunks(store):
    embedder = RecordedEmbedder()
    store.sync(load_chunks("docs"), embedder)
    with FakeClaude(["2.000 đồng [1]."]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        text, sources = Assistant(store, embedder, client).ask("Trả trễ bị phạt bao nhiêu?")
        sent = fake.requests[0]["body"]["messages"][0]["content"]
    assert sources == ["borrowing.md#Trả muộn"] and "2.000 đồng cho một cuốn" in sent


def test_citations():
    assert cited_sources("x [2] [1]", HITS) == ["a.md#A", "b.md#B"]
    assert cited_sources(REFUSAL, HITS) == []
    for bad in ["x", "x (1)", "x [3]"]:
        with pytest.raises(ValueError):
            cited_sources(bad, HITS)


def test_grades():
    assert grade("5 cuốn [1]", HITS, "a.md#A", "5") == "correct"
    assert grade("5 cuốn [2]", HITS, "a.md#A", "5") == "wrong_answer"
    assert grade("5 cuốn (1)", HITS, "a.md#A", "5") == "bad_citation"
    assert grade(REFUSAL, HITS, "a.md#A", "5") == "false_refusal"
    assert grade("Có [1]", HITS, None, None) == "fabricated"


def test_exercises():
    assert format_reply("a", ["s"]) == "a\n - s"
    assert recall_by_file(["a.md#1", "a.md#2"], [["a.md#1"], []]) == {"a.md": (1, 2)}
    assert regressions({"q": "correct", "r": "fabricated"}, {"q": "fabricated", "r": "correct"}) == ["q"]
