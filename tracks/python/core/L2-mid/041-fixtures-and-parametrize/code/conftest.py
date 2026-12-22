import pytest

from accounts import AccountStore


@pytest.fixture
def store(tmp_path):
    return AccountStore(tmp_path / "accounts.json")


@pytest.fixture
def lan(store):
    store.deposit("Lan", 100)
    return "Lan"
