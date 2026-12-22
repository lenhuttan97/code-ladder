import setup_demo  # noqa: F401
from django.contrib.auth.models import User
from rest_framework.test import APIClient

from tasks.models import Project

lan, minh, hoa = (User.objects.create_user(name, password="con-meo-an-ca") for name in ("lan", "minh", "hoa"))
project = Project.objects.create(owner=lan, name="Mở quán")
project.members.add(minh)


def client_for(name):
    client = APIClient()
    token = client.post("/api/login/", {"username": name, "password": "con-meo-an-ca"}).json()["token"]
    client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
    return client


stranger = APIClient().get("/api/projects/")
print("no token:", stranger.status_code, stranger.headers["WWW-Authenticate"])
for name in ("lan", "minh", "hoa"):
    client = client_for(name)
    read = client.get("/api/projects/1/").status_code
    change = client.patch("/api/projects/1/", {"name": "Quán trà"})
    print(f"{name:5} read {read}, change {change.status_code}", change.json().get("detail", ""))
