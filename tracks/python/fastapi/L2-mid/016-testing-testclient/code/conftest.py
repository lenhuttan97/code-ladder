import pytest
from fastapi.testclient import TestClient

from app import app, get_mailer


class MailBox:
    def __init__(self):
        self.sent = []

    def __call__(self, to, text):
        self.sent.append((to, text))


@pytest.fixture
def mailbox():
    return MailBox()


@pytest.fixture
def client(mailbox):
    app.dependency_overrides[get_mailer] = lambda: mailbox
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def lan(client):
    assert client.post("/login").status_code == 204
    return client
