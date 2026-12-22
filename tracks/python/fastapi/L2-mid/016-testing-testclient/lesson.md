---
title: "Test API với TestClient"
track: python/fastapi
level: L2
prereqs:
  - tracks/python/fastapi/L2-mid/009-dependency-injection
  - tracks/python/core/L2-mid/040-pytest-basics
  - tracks/python/core/L2-mid/041-fixtures-and-parametrize
status: verified
scene3d: null
sources:
  - https://fastapi.tiangolo.com/tutorial/testing/
  - https://fastapi.tiangolo.com/advanced/testing-dependencies/
  - https://starlette.dev/testclient/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Gửi request có JSON, cookie, file tới API trong test mà không cần chạy máy chủ.
2. Kiểm tra cả mã trạng thái, thân phản hồi, header và tác dụng phụ.
3. Thay dịch vụ ngoài bằng bản giả có ghi chép.
4. Viết test bảo vệ: người lạ bị chặn, lỗi nội bộ không lộ ra ngoài.

# Giải thích

Các bài trước đã dùng `TestClient` trong vài test nhỏ. Bài này dùng nó có hệ thống.

`TestClient(app)` gọi thẳng ứng dụng trong cùng tiến trình: không mở cổng, không qua mạng, nhưng vẫn đi qua **toàn bộ** đường đi thật: định tuyến, dependency, kiểm tra dữ liệu, đổi sang JSON. Vì vậy một test qua HTTP bắt được nhiều lỗi hơn nhiều test gọi thẳng hàm.

## Kiểm tra gì cho mỗi endpoint?

1. **Đúng**: mã trạng thái và thân phản hồi.
2. **Sai dữ liệu**: 422 hoặc mã phù hợp, và dữ liệu không đổi.
3. **Không được phép**: 401 khi chưa đăng nhập, 403 khi thiếu quyền.
4. **Không tồn tại**: 404.
5. **Tác dụng phụ**: đã lưu chưa, gửi email mấy lần.

Phần lớn sự cố thật nằm ở mục 2 tới 5, còn phần lớn test người ta viết là mục 1.

Phiên bản: các bản Starlette mới cảnh báo nên cài `httpx2` thay cho `httpx` khi dùng `TestClient`. Tài liệu FastAPI hiện vẫn hướng dẫn `httpx`, và nó vẫn chạy (kiểm tra ngày 2026-12-22).

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do)

`app.py` có đăng nhập bằng cookie, tải file lên, gửi email và một bug cố ý:

```python
# module: an API with a session cookie, an upload and an outside service
from collections.abc import Callable
from typing import Annotated

from fastapi import Cookie, Depends, FastAPI, HTTPException, Request, Response, UploadFile
from fastapi.responses import JSONResponse

app = FastAPI()
SESSIONS = {"s-lan": "lan"}
MAX_BYTES = 1000


def get_mailer() -> Callable[[str, str], None]:
    raise RuntimeError("no mailer configured")


def current_user(session: Annotated[str | None, Cookie()] = None) -> str:
    if session not in SESSIONS:
        raise HTTPException(401, "chưa đăng nhập", headers={"WWW-Authenticate": "Cookie"})
    return SESSIONS[session]


@app.post("/login", status_code=204)
def login(response: Response) -> None:
    response.set_cookie("session", "s-lan", httponly=True, samesite="lax")


@app.get("/me")
def me(user: Annotated[str, Depends(current_user)]) -> dict[str, str]:
    return {"user": user}


@app.post("/files")
async def upload(file: UploadFile, user: Annotated[str, Depends(current_user)]) -> dict[str, object]:
    content = await file.read(MAX_BYTES + 1)
    if len(content) > MAX_BYTES:
        raise HTTPException(413, "file quá lớn")
    return {"name": file.filename, "size": len(content)}


@app.post("/invite", status_code=202)
def invite(email: str, send: Annotated[Callable[[str, str], None], Depends(get_mailer)]) -> None:
    send(email, "Mời bạn tham gia")


@app.get("/bug")
def bug() -> None:
    raise ZeroDivisionError("mật khẩu db là 123")


@app.exception_handler(Exception)
def unexpected(request: Request, error: Exception) -> JSONResponse:
    return JSONResponse({"detail": "lỗi máy chủ"}, status_code=500)
```

`conftest.py`:

```python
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
```

- `MailBox` là bản giả **có ghi chép**: test hỏi lại nó đã gửi gì.
- `lan` là `client` đã đăng nhập. `TestClient` giữ cookie giữa các request như trình duyệt.

`test_app.py`:

```python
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
```

```
test_app.py::test_needs_login PASSED
test_app.py::test_cookie_is_kept_between_requests PASSED
test_app.py::test_login_cookie_is_safe PASSED
test_app.py::test_upload_limit[0-200] PASSED
test_app.py::test_upload_limit[1000-200] PASSED
test_app.py::test_upload_limit[1001-413] PASSED
test_app.py::test_invite_sends_one_mail PASSED
test_app.py::test_bugs_do_not_leak_details PASSED
test_app.py::test_bugs_are_loud_in_tests PASSED
test_app.py::test_every_private_route_refuses_strangers PASSED
test_app.py::test_public_routes_are_known PASSED
```

Vài test đáng nói thêm:

- **Giới hạn file** thử đúng ba điểm: 0, vừa đủ, thừa một byte.
- **`raise_server_exceptions`**: mặc định `TestClient` ném lại lỗi của máy chủ, để bug nổ ngay trong test. Muốn kiểm tra khách **nhìn thấy** gì thì tắt nó.
- **`test_public_routes_are_known`**: ai thêm đường dẫn mới sẽ phải sửa danh sách này, và buộc phải nghĩ xem nó có cần đăng nhập không.

## Cùng làm (We Do): đăng xuất

```python
def test_logout(lan):
    assert lan.post("/logout").status_code == 204
    assert lan.get("/me").status_code == ____


def test_strangers_can_log_out_too(____):
    assert client.post("/logout").status_code == ____
```

Gợi ý: đăng xuất hai lần có phải là lỗi không? Thao tác này nên lặp lại được mà không sao.

Đáp án: `401`, `client`, `204`. Viết test trước, rồi thêm endpoint `/logout` dùng `response.delete_cookie("session")`.

## Tự làm (You Do)

1. Viết endpoint `/logout` cho qua hai test trên.
2. Bộ gửi email ném `ConnectionError`. API nên trả lời gì? Viết test rồi sửa code.
3. Dùng `client.get("/openapi.json")` để kiểm tra mọi endpoint `POST` đều khai báo phản hồi 422.
4. Xóa dòng kiểm tra `MAX_BYTES` trong `app.py`. Test nào hỏng?

Gợi ý bài 2: 502 hoặc 503 nếu email là việc chính; vẫn 202 nếu nó được đưa vào hàng đợi.

# Lỗi hay gặp

1. **Chỉ kiểm tra `status_code == 200`.** Endpoint trả về `[]` thay vì ba phần tử vẫn đạt.
2. **Quên dọn `dependency_overrides`.** Test sau nhận bản giả của test trước, và thứ tự chạy quyết định kết quả.
3. **Dùng một `TestClient` toàn cục có đăng nhập.** Cookie của test này lọt sang test kia, nên test "chưa đăng nhập" đạt sai.
4. **Viết `async def test_...` với `TestClient`.** Test bị bỏ qua hoặc báo lỗi. `TestClient` là đồng bộ: dùng `def`.
5. **Quên `with TestClient(app)`** khi ứng dụng có `lifespan` (bài 011).
6. **Mock cả tầng dịch vụ.** Test chỉ còn kiểm tra rằng mock trả về thứ bạn bảo nó trả. Chỉ thay những gì ở ngoài hệ thống của bạn.

# Tóm tắt

- `TestClient` đi qua toàn bộ ứng dụng mà không cần mạng.
- Mỗi endpoint: đúng, sai dữ liệu, không được phép, không tồn tại, tác dụng phụ.
- Fixture cho client, người dùng đã đăng nhập, dịch vụ giả.
- Tắt `raise_server_exceptions` khi muốn xem khách nhận được gì.

Bài tiếp theo: `017-project-bookmarks-api`, ghép cấu hình, cơ sở dữ liệu và test vào một dự án.
