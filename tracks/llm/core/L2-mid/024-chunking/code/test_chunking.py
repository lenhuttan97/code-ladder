import pytest

from chunking import STRATEGIES, by_chars, by_paragraphs, by_sections, chunks_for, documents
from evaluate import VECTORS, found_within, mrr, positions, recall_at
from exercises import by_sentences, lost_fragments, with_sentence_overlap
from questions import QUESTIONS


def test_by_chars_covers_the_text():
    assert by_chars("abcdefgh", 3) == ["abc", "def", "gh"]
    assert by_chars("abcdefgh", 4, 2) == ["abcd", "cdef", "efgh"]


def test_by_paragraphs_never_splits_a_paragraph():
    assert by_paragraphs("aa\n\nbb\n\ncccccccc", 6) == ["aa\n\nbb", "cccccccc"]


def test_by_sections_prefixes_the_headings():
    assert by_sections("# T\n\nintro\n\n## A\n\nbody")[1] == "T > A\nbody"


def test_every_answer_is_in_its_document():
    for _, file, fragment in QUESTIONS:
        assert " ".join(fragment.split()) in " ".join(documents()[file].split())


def test_every_chunk_has_a_vector():
    for name in STRATEGIES:
        assert all("passage: " + chunk in VECTORS for _, chunk in chunks_for(name))


def test_metrics():
    assert recall_at([1, None, 3, 2], 2) == 0.5
    assert mrr([1, None, 4, 2]) == pytest.approx((1 + 0.25 + 0.5) / 4)


def test_big_chunks_win_recall_at_one_but_lose_on_a_small_budget():
    assert recall_at(positions("800 ký tự"), 1) > recall_at(positions("theo mục"), 1)
    assert found_within("800 ký tự", 400) < found_within("theo mục", 400)


def test_by_sentences():
    assert by_sentences("Một. Hai. Ba bốn năm.", 9) == ["Một. Hai.", "Ba bốn năm."]


def test_lost_fragments():
    assert lost_fragments(["abc", "def"], ["bc", "cd"]) == ["cd"]


def test_with_sentence_overlap():
    assert with_sentence_overlap(["A. B.", "C."]) == ["A. B.", "B. C."]
