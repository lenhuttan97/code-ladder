import anthropic
import pytest

from exercises import footnotes, numbers_not_in_sources, refs_in_order
from fake_claude import FakeClaude
from prompt import REFUSAL, build_user, check_answer
from questions import ANSWERABLE
from rag import answer
from retrieve import search

HITS = [(0.9, "A", "Hạn là 15 ngày."), (0.8, "B", "Phí là 25.000 đồng.")]


def ask(reply, question=ANSWERABLE[0][0]):
    with FakeClaude([reply]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        return answer(client, question), fake.requests[0]["body"]


def test_documents_are_numbered_from_one():
    prompt = build_user("q", HITS)
    assert '<document id="1" source="A">' in prompt and '<document id="2" source="B">' in prompt


def test_answer_returns_the_cited_sources_and_sends_the_documents():
    (text, sources), body = ask("15 ngày [1].")
    assert sources == [search(ANSWERABLE[0][0])[0][1]]
    assert search(ANSWERABLE[0][0])[0][2] in body["messages"][0]["content"]
    assert REFUSAL in body["system"]


def test_refusal_has_no_sources():
    assert check_answer(f" {REFUSAL} ", HITS) == []


@pytest.mark.parametrize("reply", ["15 ngày.", "15 ngày [3].", "15 ngày [0]."])
def test_untrustworthy_answers_are_rejected(reply):
    with pytest.raises(ValueError):
        check_answer(reply, HITS)


def test_retrieval_finds_every_fact():
    for question, fact in ANSWERABLE:
        assert any(fact in text for _, _, text in search(question)), question


def test_refs_and_footnotes():
    assert refs_in_order("a [2] b [1] c [2]") == [2, 1]
    assert footnotes("x [2].", HITS) == "x [2].\n[2] B"


def test_numbers_not_in_sources():
    assert numbers_not_in_sources("15 ngày [1].", HITS) == []
    assert numbers_not_in_sources("Phí 30.000 đồng [2].", HITS) == ["30.000"]
