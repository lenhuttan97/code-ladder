import tempfile
from pathlib import Path

from fastapi.testclient import TestClient

from app import create_app

with tempfile.TemporaryDirectory() as folder:
    url = f"sqlite:///{Path(folder) / 'shop.db'}"
    with TestClient(create_app(url)) as client:
        print(client.post("/products", json={"name": "Trà", "stock": 2}).json())
        print(client.post("/products", json={"name": "Trà"}).status_code, client.get("/products/9").status_code)
        print(client.post("/products/1/sell?quantity=2").json(), client.post("/products/1/sell").json())
    with TestClient(create_app(url)) as client:
        print("after a restart:", client.get("/products").json())
