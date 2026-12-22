from wordcount import top_words


def test_counts_without_case():
    assert top_words("Trà trà bánh", 1) == [("trà", 2)]


def test_empty_text():
    assert top_words("") == []
