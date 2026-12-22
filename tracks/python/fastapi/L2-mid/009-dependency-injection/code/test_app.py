import pytest
from fastapi.testclient import TestClient

from app import app, get_store, get_user


class FakeStore:
    def list(self, page):
        return [f"{page.offset}+{page.limit}"]


@pytest.fixture
def client():
    app.dependency_overrides[get_store] = FakeStore
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_uses_the_fake_store(client):
    app.dependency_overrides[get_user] = lambda: "minh"
    assert client.get("/notes").json() == {"user": "minh", "notes": ["0+20"]}


def test_real_user_check_still_applies(client):
    assert client.get("/notes").status_code == 401


@pytest.mark.parametrize(("user", "status"), [("minh", 403), ("admin", 204)])
def test_delete_needs_admin(client, user, status):
    app.dependency_overrides[get_user] = lambda: user
    assert client.delete("/notes").status_code == status
