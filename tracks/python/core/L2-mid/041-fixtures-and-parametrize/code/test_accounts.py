import pytest

from accounts import grade


def test_starts_empty(store):
    assert store.balances() == {}


def test_deposit_adds_up(store, lan):
    store.deposit(lan, 50)
    assert store.balances() == {"Lan": 150}


@pytest.mark.parametrize("amount", [0, -1])
def test_rejects_bad_amount(store, lan, amount):
    with pytest.raises(ValueError):
        store.deposit(lan, amount)
    assert store.balances() == {"Lan": 100}


@pytest.mark.parametrize(
    ("score", "expected"),
    [(10, "giỏi"), (8, "giỏi"), (7.9, "đạt"), (5, "đạt"), (4.9, "chưa đạt"), (0, "chưa đạt")],
)
def test_grade_boundaries(score, expected):
    assert grade(score) == expected


@pytest.mark.parametrize("score", [pytest.param(-0.1, id="too low"), pytest.param(10.1, id="too high")])
def test_grade_rejects(score):
    with pytest.raises(ValueError, match="out of range"):
        grade(score)
