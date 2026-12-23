import pytest

from cases import CASES
from exercises import gate, majority, needs_human
from graders import HUMAN, agreement, code_grader, confusion, kappa, load_replies, verdict, verdicts
from regression import compare


def test_verdict_parsing():
    assert verdict("pass") == "pass"
    assert verdict("Fail.\nLý do: ...") == "fail"
    assert verdict("1. đủ ý\nVERDICT: **pass**") == "pass"
    assert verdict("<answer>Đền gấp đôi") is None
    assert verdict("Câu trả lời này passed") is None


def test_code_grader_only_sees_digits():
    assert code_grader("14 ngày", "Hai tuần.") == "fail"
    assert code_grader("14 ngày", "14 ngày làm việc.") == "pass"


def test_kappa():
    assert kappa(["pass", "fail"], ["pass", "fail"]) == 1
    assert kappa(["pass", "pass"], ["pass", "fail"]) == 0
    assert agreement(["pass", None], ["pass", "fail"]) == 0.5


def test_every_run_covers_every_case():
    assert all(len(replies) == len(CASES) for replies in load_replies()["replies"].values())
    assert len(verdicts("code")) == len(HUMAN)


def test_confusion():
    assert confusion(["pass", "fail", None], ["fail", "pass", "pass"]) == {
        "false_pass": 1, "false_fail": 1, "unreadable": 1}


def test_compare():
    assert compare(["pass", "pass"], ["fail", "fail"], ["fail", "pass"]) == ([0], [1])


def test_exercises():
    assert majority(["pass", "pass"], ["fail", "pass"], ["pass", None]) == ["pass", "pass"]
    assert majority(["pass"], ["fail"]) == [None]
    assert needs_human(["pass", None, "fail"], ["fail", None, "fail"]) == [0, 1]
    assert gate(0.8, 0.9, []) and not gate(0.8, 0.9, [3]) and not gate(0.9, 0.8, [])
