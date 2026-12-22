import asyncio
import time

import pytest
from fastapi.testclient import TestClient

from dashboard import app, get_fetch


@pytest.fixture
def client():
    yield TestClient(app)
    app.dependency_overrides.clear()


def use(fetch):
    app.dependency_overrides[get_fetch] = lambda: fetch


def test_calls_run_together(client):
    async def fetch(name):
        await asyncio.sleep(0.05)
        return name.upper()

    use(fetch)
    start = time.perf_counter()
    assert client.get("/dashboard").json() == {"weather": "WEATHER", "news": "NEWS", "stocks": "STOCKS"}
    assert time.perf_counter() - start < 0.14


def test_a_broken_or_slow_service_becomes_null(client):
    async def fetch(name):
        if name == "news":
            raise ConnectionError
        await asyncio.sleep(5 if name == "stocks" else 0)
        return "ok"

    use(fetch)
    assert client.get("/dashboard").json() == {"weather": "ok", "news": None, "stocks": None}
