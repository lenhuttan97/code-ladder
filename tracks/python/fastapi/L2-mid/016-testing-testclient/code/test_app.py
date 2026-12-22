import pytest
from fastapi.testclient import TestClient

from app import MAX_BYTES, app


def test_needs_login(client):
    response = client.get("/me")
    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "Cookie"


def test_cookie_is_kept_between_requests(lan):
    assert lan.get("/me").json() == {"user": "lan"}


def test_login_cookie_is_safe(client):
    cookie = client.post("/login").headers["set-cookie"].lower()
    assert "httponly" in cookie and "samesite=lax" in cookie


@pytest.mark.parametrize(("size", "status"), [(0, 200), (MAX_BYTES, 200), (MAX_BYTES + 1, 413)])
def test_upload_limit(lan, size, status):
    response = lan.post("/files", files={"file": ("ảnh.png", b"x" * size)})
    assert response.status_code == status


def test_invite_sends_one_mail(client, mailbox):
    assert client.post("/invite", params={"email": "minh@example.com"}).status_code == 202
    assert mailbox.sent == [("minh@example.com", "Mời bạn tham gia")]


def test_bugs_do_not_leak_details(client):
    quiet = TestClient(app, raise_server_exceptions=False)
    response = quiet.get("/bug")
    assert (response.status_code, response.json()) == (500, {"detail": "lỗi máy chủ"})


def test_bugs_are_loud_in_tests(client):
    with pytest.raises(ZeroDivisionError):
        client.get("/bug")


def test_every_private_route_refuses_strangers(client):
    private = {("GET", "/me"), ("POST", "/files")}
    for method, path in private:
        files = {"file": ("a", b"x")} if method == "POST" else None
        assert client.request(method, path, files=files).status_code == 401, path


def test_public_routes_are_known(client):
    paths = client.get("/openapi.json").json()["paths"]
    assert {(method.upper(), path) for path, methods in paths.items() for method in methods} == {
        ("POST", "/login"), ("GET", "/me"), ("POST", "/files"), ("POST", "/invite"), ("GET", "/bug"),
    }
