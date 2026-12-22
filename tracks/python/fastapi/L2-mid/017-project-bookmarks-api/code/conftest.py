import pytest
from fastapi.testclient import TestClient

from bookmarks.api import create_app
from bookmarks.config import Settings

TOKEN = "test-token-0123456789"


@pytest.fixture
def app(tmp_path):
    return create_app(Settings(
        _env_file=None, database_url=f"sqlite:///{tmp_path / 'test.db'}", api_token=TOKEN, max_tags=2, check_timeout=0.05
    ))


@pytest.fixture
def client(app):
    with TestClient(app, headers={"Authorization": f"Bearer {TOKEN}"}) as client:
        yield client


@pytest.fixture
def add(client):
    def add(path, *tags):
        return client.post("/bookmarks", json={"url": f"https://example.com/{path}", "title": path, "tags": tags})

    return add
