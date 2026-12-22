import asyncio

import pytest
from pydantic import ValidationError
from sqlalchemy import event

from bookmarks.api import get_link_checker
from bookmarks.config import Settings


@pytest.mark.parametrize("header", ["", "Bearer sai", "Bearer ", "bearer token có dấu"])
def test_every_route_needs_the_token(client, header):
    for method, path in (("GET", "/bookmarks"), ("POST", "/bookmarks"), ("POST", "/bookmarks/check")):
        assert client.request(method, path, json={}, headers={"Authorization": header.encode()}).status_code == 401


def test_short_token_stops_the_start():
    with pytest.raises(ValidationError, match="api_token"):
        Settings(_env_file=None, api_token="short")


def test_add_sorts_and_deduplicates_tags(add):
    response = add("a", "web", "api", "web")
    assert response.status_code == 201
    assert response.json() == {"id": 1, "url": "https://example.com/a", "title": "a", "tags": ["api", "web"]}


def test_tags_are_shared_between_bookmarks(add, client):
    add("a", "web")
    assert add("b", "web", "sql").status_code == 201
    assert [item["title"] for item in client.get("/bookmarks?tag=web").json()] == ["b", "a"]
    assert [item["title"] for item in client.get("/bookmarks?tag=sql").json()] == ["b"]
    assert client.get("/bookmarks?tag=none").json() == []


def test_duplicate_url(add, client):
    add("a")
    assert add("a", "new").status_code == 409
    assert len(client.get("/bookmarks").json()) == 1


@pytest.mark.parametrize("body", [
    {"url": "javascript:alert(1)", "title": "x"},
    {"url": "https://example.com", "title": " "},
    {"url": "https://example.com", "title": "x", "tags": ["Có Dấu"]},
    {"url": "https://example.com", "title": "x", "tags": ["a", "b", "c"]},
])
def test_rejects_bad_input(client, body):
    assert client.post("/bookmarks", json=body).status_code == 422
    assert client.get("/bookmarks").json() == []


def test_listing_uses_a_fixed_number_of_queries(app, add, client):
    for n in range(10):
        add(str(n), f"t{n}")
    queries = []
    event.listen(app.state.engine, "before_cursor_execute", lambda *args: queries.append(args[2]))
    assert len(client.get("/bookmarks").json()) == 10
    assert len(queries) == 2


def test_check_links(app, add, client):
    async def checker(url):
        if url.endswith("slow"):
            await asyncio.sleep(5)
        return url.endswith("ok")

    app.dependency_overrides[get_link_checker] = lambda: checker
    for path in ("ok", "dead", "slow"):
        add(path)
    assert client.post("/bookmarks/check").json() == {
        "https://example.com/slow": None, "https://example.com/dead": False, "https://example.com/ok": True,
    }
