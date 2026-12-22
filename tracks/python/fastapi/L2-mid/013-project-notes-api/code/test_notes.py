from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient

from notes.api import create_app


@pytest.fixture
def client(tmp_path):
    url = f"sqlite:///{tmp_path / 'test.db'}"
    config = Config(Path(__file__).parent / "alembic.ini")
    config.set_main_option("sqlalchemy.url", url)
    command.upgrade(config, "head")
    command.check(config)
    with TestClient(create_app(url)) as client:
        yield client


@pytest.fixture
def notes(client):
    for data in ({"title": "Mua trà"}, {"title": "Quan trọng", "pinned": True}, {"title": "Học", "body": "giảm 50%"}):
        assert client.post("/notes", json=data).status_code == 201


def titles(response):
    return [note["title"] for note in response.json()["items"]]


def test_pinned_first_then_newest(client, notes):
    response = client.get("/notes")
    assert titles(response) == ["Quan trọng", "Học", "Mua trà"]
    assert response.json()["total"] == 3


def test_pages_do_not_overlap(client, notes):
    pages = [client.get(f"/notes?limit=2&offset={offset}") for offset in (0, 2, 4)]
    assert [titles(page) for page in pages] == [["Quan trọng", "Học"], ["Mua trà"], []]
    assert {page.json()["total"] for page in pages} == {3}


@pytest.mark.parametrize(("q", "expected"), [("50%", ["Học"]), ("%", ["Học"]), ("mua", ["Mua trà"]), ("xyz", [])])
def test_search(client, notes, q, expected):
    assert titles(client.get("/notes", params={"q": q})) == expected


def test_patch_changes_only_what_was_sent(client, notes):
    updated = client.patch("/notes/3", json={"pinned": True}).json()
    assert (updated["title"], updated["body"], updated["pinned"]) == ("Học", "giảm 50%", True)
    assert client.patch("/notes/3", json={}).json() == updated


@pytest.mark.parametrize("body", [{"title": "  "}, {"title": None}, {"id": 9}, {"title": "x" * 121}])
def test_patch_rejects_bad_input(client, notes, body):
    assert client.patch("/notes/1", json=body).status_code == 422
    assert client.get("/notes/1").json()["title"] == "Mua trà"


def test_delete_then_404(client, notes):
    assert client.delete("/notes/1").status_code == 204
    for response in (client.get("/notes/1"), client.delete("/notes/1"), client.patch("/notes/1", json={"title": "x"})):
        assert (response.status_code, response.json()) == (404, {"detail": "không có ghi chú 1"})


@pytest.mark.parametrize("query", ["limit=0", "limit=101", "offset=-1"])
def test_page_limits(client, query):
    assert client.get(f"/notes?{query}").status_code == 422
