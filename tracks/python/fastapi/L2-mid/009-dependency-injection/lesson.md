---
title: "Dependency injection: endpoint chỉ xin, không tự tạo"
track: python/fastapi
level: L2
prereqs:
  - tracks/python/fastapi/L1-junior/003-query-params
  - tracks/python/core/L2-mid/033-context-managers
status: verified
scene3d: null
sources:
  - https://fastapi.tiangolo.com/tutorial/dependencies/
  - https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/
  - https://fastapi.tiangolo.com/advanced/testing-dependencies/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tách phần lặp lại (phân trang, đăng nhập, kết nối) thành dependency.
2. Viết dependency có `yield` để mở rồi luôn đóng tài nguyên.
3. Ghép dependency này dựa trên dependency khác.
4. Thay dependency thật bằng bản giả khi test.

# Giải thích

Bài 003 khai báo `limit` và `offset` trong một endpoint. Có mười endpoint dạng danh sách thì chép mười lần. Đọc token cũng vậy, mở kết nối cũng vậy.

**Dependency** là một hàm bình thường. Endpoint ghi trong tham số: "tôi cần kết quả của hàm này", bằng `Annotated[Kiểu, Depends(hàm)]`. FastAPI gọi hàm đó trước, rồi đưa kết quả vào. Điều đáng giá: hàm dependency cũng khai báo được query, header, và xin dependency khác, y như một endpoint.

Bạn đã gặp ý này ở fixture của pytest (`python/core#041`): ghi tên thứ mình cần, không tự tạo.

## Ba lợi ích

- Quy tắc viết một chỗ.
- Endpoint chỉ còn việc chính của nó.
- Khi test, thay được phần khó (cơ sở dữ liệu, dịch vụ ngoài) mà không sửa code.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do): API ghi chú

`app.py`:

```python
# module: the API
from collections.abc import Iterator
from dataclasses import dataclass
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException, Query

app = FastAPI()
LOG: list[str] = []


@dataclass(frozen=True)
class Page:
    limit: int
    offset: int


def get_page(limit: Annotated[int, Query(ge=1, le=100)] = 20, offset: Annotated[int, Query(ge=0)] = 0) -> Page:
    return Page(limit, offset)


class NoteStore:
    def __init__(self) -> None:
        self.notes = ["mua trà", "học FastAPI", "gọi mẹ"]

    def list(self, page: Page) -> list[str]:
        return self.notes[page.offset : page.offset + page.limit]


def get_store() -> Iterator[NoteStore]:
    LOG.append("open")
    try:
        yield NoteStore()
    finally:
        LOG.append("close")


def get_user(x_token: Annotated[str | None, Header()] = None) -> str:
    users = {"token-lan": "lan"}
    if x_token not in users:
        raise HTTPException(401, "token không hợp lệ")
    return users[x_token]


def require_admin(user: Annotated[str, Depends(get_user)]) -> str:
    if user != "admin":
        raise HTTPException(403, "chỉ dành cho quản trị")
    return user


PageDep = Annotated[Page, Depends(get_page)]
StoreDep = Annotated[NoteStore, Depends(get_store)]
UserDep = Annotated[str, Depends(get_user)]


@app.get("/notes")
def list_notes(user: UserDep, page: PageDep, store: StoreDep) -> dict[str, object]:
    LOG.append("work")
    return {"user": user, "notes": store.list(page)}


@app.get("/broken")
def broken(store: StoreDep) -> None:
    raise HTTPException(500, "hỏng")


@app.delete("/notes", dependencies=[Depends(require_admin)], status_code=204)
def delete_all() -> None:
    LOG.append("deleted")
```

- `get_page` có luôn kiểm tra khoảng giá trị; mọi endpoint dùng `PageDep` đều được bảo vệ như nhau.
- `get_store` có `yield`: phần trước chạy trước endpoint, phần trong `finally` chạy sau, kể cả khi có lỗi.
- `require_admin` xin `get_user`, tạo thành chuỗi: đọc token, tìm người dùng, kiểm tra quyền.
- `PageDep = Annotated[...]` là tên gọi tắt, để chữ ký endpoint ngắn gọn.
- `delete_all` không cần giá trị trả về của dependency, chỉ cần nó **chặn** người không có quyền, nên khai báo trong `dependencies=[...]`.

`demo.py`:

```python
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
```

```
{'user': 'lan', 'notes': ['học FastAPI', 'gọi mẹ']}
order: ['open', 'work', 'close']
422 401
closed after an error: ['open', 'close']
lan deletes: 403
```

Lan bị từ chối khi xóa: 403 nghĩa là "biết bạn là ai, nhưng không cho phép", khác với 401 "chưa biết bạn là ai".

### Gọi mấy lần?

`cache.py` có hai nơi cùng cần `get_settings`:

```
5 VND | calls in one request: 1
calls after two requests: 2
```

Trong **một** request, mỗi dependency chỉ chạy một lần và được dùng chung. Request sau thì chạy lại.

## Cùng làm (We Do): đo thời gian xử lý

```python
def get_timer() -> Iterator[None]:
    start = time.perf_counter()
    ____
    ____:
        logger.info("took %.3fs", time.perf_counter() - start)


@app.get("/report", dependencies=[____(get_timer)])
def report(): ...
```

Gợi ý: muốn ghi thời gian cả khi endpoint bị lỗi thì cần cấu trúc nào? Endpoint có dùng giá trị của dependency này không?

Đáp án: `try: yield` với `finally:`, và `Depends`.

## Tự làm (You Do)

1. Viết `get_note(note_id, store)` trả về ghi chú, hoặc ném 404. Dùng nó cho `GET`, `PATCH`, `DELETE /notes/{note_id}`.
2. Viết `require_role(role)` nhận tham số: `Depends(require_role("editor"))`. Gợi ý: một hàm trả về hàm.
3. Viết test cho endpoint xóa mà không cần token thật.

Lời giải bài 3 nằm trong `test_app.py`:

```python
import pytest
from fastapi.testclient import TestClient

from app import app, get_store, get_user


class FakeStore:
    def list(self, page):
        return [f"{page.offset}+{page.limit}"]


@pytest.fixture
def client():
    app.dependency_overrides[get_store] = FakeStore
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_uses_the_fake_store(client):
    app.dependency_overrides[get_user] = lambda: "minh"
    assert client.get("/notes").json() == {"user": "minh", "notes": ["0+20"]}


def test_real_user_check_still_applies(client):
    assert client.get("/notes").status_code == 401


@pytest.mark.parametrize(("user", "status"), [("minh", 403), ("admin", 204)])
def test_delete_needs_admin(client, user, status):
    app.dependency_overrides[get_user] = lambda: user
    assert client.delete("/notes").status_code == status
```

`app.dependency_overrides` ánh xạ hàm gốc sang bản thay. Phải `clear()` sau mỗi test, nếu không bản giả còn dính sang test sau.

# Lỗi hay gặp

1. **Viết `Depends(get_store())`.** Bạn đang gọi hàm lúc khởi động. Đưa chính hàm: `Depends(get_store)`.
2. **`yield` không có `finally`.** Endpoint ném lỗi thì phần đóng không chạy.
3. **Override sai khóa.** `dependency_overrides` cần đúng **đối tượng hàm** mà endpoint đang dùng. Nhập từ đúng module.
4. **Kiểm tra quyền trong thân từng endpoint.** Quên một chỗ là thành lỗ hổng. Đặt dependency cho cả router: `APIRouter(dependencies=[Depends(require_admin)])`.
5. **Dùng `Depends` cho mọi thứ.** Hàm tính thuế thuần túy thì gọi trực tiếp. Dependency dành cho thứ gắn với request hoặc cần thay khi test.

# Tóm tắt

- `Annotated[Kiểu, Depends(hàm)]`: endpoint nói mình cần gì.
- `yield` trong `try/finally` cho tài nguyên phải đóng.
- Dependency xin được dependency khác; mỗi cái chạy một lần mỗi request.
- `dependency_overrides` để thay khi test, và nhớ dọn.

Bài tiếp theo: `010-sqlalchemy-orm`, làm việc với cơ sở dữ liệu qua đối tượng Python.
