import pytest


@pytest.fixture(scope="module")
def cart():
    return []


def test_add(cart):
    cart.append("trà")
    assert cart == ["trà"]


def test_starts_empty(cart):
    assert cart == []


@pytest.fixture
def user():
    return {"name": "Lan"}


def test_forgot_parameter():
    assert user["name"] == "Lan"
