import pytest


def check_email():
    assert "@" in "lan"


def test_returns_instead_of_asserting():
    return 1 + 1 == 3


def test_raises_block_is_too_big():
    with pytest.raises(ValueError):
        number = int("x")
        assert number == 999
