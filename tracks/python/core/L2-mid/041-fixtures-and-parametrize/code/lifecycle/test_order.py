import pytest


@pytest.fixture(scope="module")
def database():
    print("[open database]", end=" ")
    yield "db"
    print("[close database]", end=" ")


@pytest.fixture
def transaction(database):
    print("[begin]", end=" ")
    yield f"{database} transaction"
    print("[rollback]", end=" ")


def test_first(transaction):
    print("first", end=" ")


def test_second(transaction):
    print("second", end=" ")
