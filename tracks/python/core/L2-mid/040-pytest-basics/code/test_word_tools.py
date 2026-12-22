import pytest

from word_tools import longest, slug


def test_slug_joins_words():
    assert slug("Học Python") == "học-python"


def test_slug_ignores_extra_spaces():
    assert slug("  Học   Python ") == "học-python"


def test_longest_returns_first_when_tied():
    assert longest(["an", "bình", "dung"]) == "bình"


def test_longest_needs_words():
    with pytest.raises(ValueError):
        longest([])
