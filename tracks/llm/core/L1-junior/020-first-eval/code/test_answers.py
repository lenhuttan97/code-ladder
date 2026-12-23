import json

from answers import format_failures, is_clean_label, regressions, should_ship
from grade import grade, load_cases, score

CASES = load_cases()


def test_the_set_is_usable():
    assert len(CASES) == 20 and len({c["id"] for c in CASES}) == 20
    assert {c["expected"] for c in CASES} == {"shipping", "return", "other"}


def test_grade_is_strict_about_extra_words():
    assert grade(" OTHER\n", "other") and not grade("Nhãn: other", "other")


def test_score_counts_missing_answers_as_wrong():
    result = score(CASES[:2], {"1": "shipping"})
    assert result["passed"] == {1} and result["by_tag"] == {"shipping": (1, 2)}


def test_format_failures():
    assert not is_clean_label("<shipping>")
    assert format_failures({"10": "x", "2": "y", "3": "other"}) == ["2", "10"]


def test_ship_rule():
    before, better = {"passed": {1, 2}}, {"passed": {1, 2, 3}}
    traded = {"passed": {1, 3, 4}}
    assert should_ship(before, better) and not should_ship(before, traded)
    assert regressions(before["passed"], traded["passed"]) == [2]


def test_recorded_run_covers_every_case():
    run = json.load(open("run_2026-12-23.json", encoding="utf-8"))
    for answers in run["answers"].values():
        assert set(answers) == {str(c["id"]) for c in CASES}
