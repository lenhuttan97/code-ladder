from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

calls = []


def get_settings():
    calls.append("settings")
    return {"currency": "VND"}


def get_formatter(settings: Annotated[dict, Depends(get_settings)]):
    return lambda amount: f"{amount} {settings['currency']}"


app = FastAPI()


@app.get("/price")
def price(settings: Annotated[dict, Depends(get_settings)], show: Annotated[object, Depends(get_formatter)]):
    return show(5)


client = TestClient(app)
print(client.get("/price").json(), "| calls in one request:", len(calls))
client.get("/price")
print("calls after two requests:", len(calls))
