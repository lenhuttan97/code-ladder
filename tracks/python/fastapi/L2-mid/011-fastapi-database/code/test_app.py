from concurrent.futures import ThreadPoolExecutor

import pytest
from fastapi.testclient import TestClient

from app import create_app


@pytest.fixture
def client(tmp_path):
    with TestClient(create_app(f"sqlite:///{tmp_path / 'test.db'}")) as client:
        yield client


@pytest.fixture
def tea(client):
    return client.post("/products", json={"name": "Trà", "stock": 5}).json()


def test_create_and_read(client, tea):
    assert client.get(f"/products/{tea['id']}").json() == {"id": 1, "name": "Trà", "stock": 5}


def test_duplicate_name_leaves_the_app_usable(client, tea):
    assert client.post("/products", json={"name": "Trà"}).status_code == 409
    assert len(client.get("/products").json()) == 1


@pytest.mark.parametrize(("quantity", "status", "left"), [(5, 200, 0), (6, 409, 5), (0, 409, 5), (-1, 409, 5)])
def test_sell(client, tea, quantity, status, left):
    assert client.post(f"/products/1/sell?quantity={quantity}").status_code == status
    assert client.get("/products/1").json()["stock"] == left


def test_concurrent_sales_never_oversell(client, tea):
    with ThreadPoolExecutor(8) as pool:
        statuses = list(pool.map(lambda _: client.post("/products/1/sell").status_code, range(12)))
    assert sorted(statuses) == [200] * 5 + [409] * 7
    assert client.get("/products/1").json()["stock"] == 0
