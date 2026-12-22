from fastapi.testclient import TestClient

from app import LOG, app

client = TestClient(app)
lan = {"X-Token": "token-lan"}

print(client.get("/notes?limit=2&offset=1", headers=lan).json())
print("order:", LOG)
print(client.get("/notes?limit=0", headers=lan).status_code, client.get("/notes").status_code)

LOG.clear()
client.get("/broken")
print("closed after an error:", LOG)
print("lan deletes:", client.delete("/notes", headers=lan).status_code)
