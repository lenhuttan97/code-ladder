---
title: "Mini-project: API bookmark có cấu hình, database và test"
track: python/fastapi
level: L2
prereqs:
  - tracks/python/fastapi/L2-mid/014-async-endpoints
  - tracks/python/fastapi/L2-mid/015-settings
  - tracks/python/fastapi/L2-mid/016-testing-testclient
status: verified
scene3d: null
sources:
  - https://fastapi.tiangolo.com/tutorial/testing/
  - https://docs.python.org/3/library/secrets.html#secrets.compare_digest
  - https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Dựng một API hoàn chỉnh từ cấu hình, cơ sở dữ liệu, dịch vụ và endpoint.
2. Bảo vệ cả nhóm route bằng một token đọc từ môi trường.
3. Kết hợp code đồng bộ (SQLAlchemy) với bất đồng bộ (gọi mạng) đúng cách.
4. Viết bộ test bắt được lỗi quyền, lỗi N+1 và lỗi mạng.

# Giải thích

Dự án cuối của bậc L2. Yêu cầu: lưu địa chỉ web kèm nhãn, lọc theo nhãn, kiểm tra liên kết nào đã chết. Chỉ chủ nhân có token mới dùng được.

```text
bookmarks/
├─ config.py    Settings từ môi trường (015)
├─ models.py    Bookmark, Tag, bảng nối (010)
├─ schemas.py   dữ liệu vào và ra (008)
├─ service.py   nghiệp vụ, không biết HTTP (013)
└─ api.py       endpoint, dependency, create_app (009, 011, 014)
```

Hai quyết định cần nghĩ trước:

- **Token** được so bằng `secrets.compare_digest`. So bằng `==` dừng ở ký tự sai đầu tiên, nên thời gian trả lời lộ dần token.
- **Kiểm tra liên kết** là gọi mạng, nên dùng `async`. Phần đọc cơ sở dữ liệu là đồng bộ, nên được đẩy sang luồng khác.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do)

`config.py` và `models.py`:

```python
from typing import Annotated

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="BOOKMARKS_", env_file=".env", extra="ignore")

    database_url: str = "sqlite:///bookmarks.db"
    api_token: Annotated[SecretStr, Field(min_length=16)]
    max_tags: Annotated[int, Field(ge=1, le=50)] = 5
    check_timeout: Annotated[float, Field(gt=0, le=30)] = 3.0
```

```python
from sqlalchemy import Column, ForeignKey, String, Table
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


bookmark_tags = Table(
    "bookmark_tags",
    Base.metadata,
    Column("bookmark_id", ForeignKey("bookmarks.id", ondelete="CASCADE"), primary_key=True),
    Column("tag_id", ForeignKey("tags.id"), primary_key=True),
)


class Tag(Base):
    __tablename__ = "tags"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30), unique=True)


class Bookmark(Base):
    __tablename__ = "bookmarks"

    id: Mapped[int] = mapped_column(primary_key=True)
    url: Mapped[str] = mapped_column(String(2000), unique=True)
    title: Mapped[str] = mapped_column(String(200))
    tags: Mapped[list[Tag]] = relationship(secondary=bookmark_tags, order_by=Tag.name)
```

`service.py`:

```python
from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from bookmarks.models import Bookmark, Tag


class BookmarkError(Exception):
    pass


class DuplicateUrl(BookmarkError):
    pass


class TooManyTags(BookmarkError):
    pass


class BookmarkService:
    def __init__(self, session: Session, max_tags: int) -> None:
        self._session = session
        self._max_tags = max_tags

    def add(self, url: str, title: str, tags: list[str]) -> Bookmark:
        if len(tags) > self._max_tags:
            raise TooManyTags(f"tối đa {self._max_tags} nhãn")
        bookmark = Bookmark(url=url, title=title, tags=self._tags(tags))
        self._session.add(bookmark)
        try:
            self._session.commit()
        except IntegrityError as error:
            self._session.rollback()
            raise DuplicateUrl(url) from error
        return bookmark

    def list(self, tag: str | None, limit: int, offset: int) -> Sequence[Bookmark]:
        statement = select(Bookmark).options(selectinload(Bookmark.tags)).order_by(Bookmark.id.desc())
        if tag:
            statement = statement.where(Bookmark.tags.any(Tag.name == tag))
        return self._session.scalars(statement.limit(limit).offset(offset)).all()

    def get(self, bookmark_id: int) -> Bookmark | None:
        return self._session.get(Bookmark, bookmark_id)

    def _tags(self, names: list[str]) -> list[Tag]:
        known = {tag.name: tag for tag in self._session.scalars(select(Tag).where(Tag.name.in_(names)))}
        return [known.get(name) or Tag(name=name) for name in names]
```

`_tags` lấy mọi nhãn đã có bằng **một** câu truy vấn, rồi chỉ tạo những nhãn còn thiếu.

`api.py`:

```python
import asyncio
import secrets
from collections.abc import AsyncIterator, Awaitable, Callable, Iterator
from contextlib import asynccontextmanager
from typing import Annotated

import httpx
from fastapi import APIRouter, Depends, FastAPI, Header, HTTPException, Query, Request
from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session

from bookmarks.config import Settings
from bookmarks.models import Base, Bookmark
from bookmarks.schemas import BookmarkIn, BookmarkOut
from bookmarks.service import BookmarkService, DuplicateUrl, TooManyTags

LinkChecker = Callable[[str], Awaitable[bool]]


def get_settings(request: Request) -> Settings:
    return request.app.state.settings


SettingsDep = Annotated[Settings, Depends(get_settings)]


def require_token(settings: SettingsDep, authorization: Annotated[str, Header()] = "") -> None:
    expected = f"Bearer {settings.api_token.get_secret_value()}"
    if not secrets.compare_digest(authorization.encode(), expected.encode()):
        raise HTTPException(401, "token không hợp lệ", headers={"WWW-Authenticate": "Bearer"})


def get_service(request: Request, settings: SettingsDep) -> Iterator[BookmarkService]:
    with Session(request.app.state.engine) as session:
        yield BookmarkService(session, settings.max_tags)


async def link_is_alive(url: str) -> bool:
    try:
        async with httpx.AsyncClient() as client:
            return (await client.head(url, follow_redirects=False)).status_code < 400
    except httpx.HTTPError:
        return False


def get_link_checker() -> LinkChecker:
    return link_is_alive


ServiceDep = Annotated[BookmarkService, Depends(get_service)]
router = APIRouter(prefix="/bookmarks", dependencies=[Depends(require_token)])


@router.post("", status_code=201, response_model=BookmarkOut)
def add_bookmark(data: BookmarkIn, service: ServiceDep) -> Bookmark:
    try:
        return service.add(str(data.url), data.title, data.tags)
    except DuplicateUrl as error:
        raise HTTPException(409, "đã lưu địa chỉ này") from error
    except TooManyTags as error:
        raise HTTPException(422, str(error)) from error


@router.get("", response_model=list[BookmarkOut])
def list_bookmarks(
    service: ServiceDep,
    tag: str | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> list[Bookmark]:
    return list(service.list(tag, limit, offset))


@router.post("/check")
async def check_links(
    service: ServiceDep, settings: SettingsDep, is_alive: Annotated[LinkChecker, Depends(get_link_checker)]
) -> dict[str, bool | None]:
    bookmarks = await asyncio.to_thread(service.list, None, 20, 0)

    async def check(url: str) -> bool | None:
        try:
            async with asyncio.timeout(settings.check_timeout):
                return await is_alive(url)
        except TimeoutError:
            return None

    urls = [bookmark.url for bookmark in bookmarks]
    return dict(zip(urls, await asyncio.gather(*map(check, urls)), strict=True))


def create_app(settings: Settings) -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        engine = create_engine(settings.database_url)
        if engine.dialect.name == "sqlite":
            event.listen(engine, "connect", lambda connection, record: connection.execute("PRAGMA foreign_keys = ON"))
        Base.metadata.create_all(engine)
        app.state.engine = engine
        yield
        engine.dispose()

    app = FastAPI(title="Bookmarks", lifespan=lifespan)
    app.state.settings = settings
    app.include_router(router)
    return app
```

- `dependencies=[Depends(require_token)]` đặt ở router: route mới tự động được bảo vệ.
- `get_link_checker` trả về hàm gọi mạng. Test thay nó, nên không test nào chạm vào internet.
- `follow_redirects=False`: không tự động đi theo chuyển hướng tới nơi lạ. Xem mục Lỗi hay gặp.

## Cùng làm (We Do): test chống N+1

Danh sách 10 bookmark, mỗi cái một nhãn. Phải chạy đúng mấy câu SQL?

```python
queries = []
event.listen(app.state.engine, "____", lambda *args: queries.append(args[2]))
assert len(client.get("/bookmarks").json()) == 10
assert len(queries) == ____
```

Gợi ý: một câu cho bookmark. `selectinload` thêm mấy câu?

Đáp án: `before_cursor_execute`, `2`. Bỏ `selectinload` trong `list` thì test này báo 11.

## Tự làm (You Do)

1. Viết các test còn lại trước khi xem lời giải: thiếu token, trùng địa chỉ, nhãn dùng chung giữa hai bookmark, địa chỉ `javascript:`, liên kết chậm.
2. Thêm `DELETE /bookmarks/{id}`. Nhãn không còn ai dùng thì xử lý thế nào?
3. Thay `create_all` bằng Alembic (bài 012), và cho fixture chạy migration.
4. Thêm nhiều người dùng: mỗi người chỉ thấy bookmark của mình. Test nào quan trọng nhất?

`conftest.py`:

```python
import pytest
from fastapi.testclient import TestClient

from bookmarks.api import create_app
from bookmarks.config import Settings

TOKEN = "test-token-0123456789"


@pytest.fixture
def app(tmp_path):
    return create_app(Settings(
        _env_file=None, database_url=f"sqlite:///{tmp_path / 'test.db'}", api_token=TOKEN, max_tags=2, check_timeout=0.05
    ))


@pytest.fixture
def client(app):
    with TestClient(app, headers={"Authorization": f"Bearer {TOKEN}"}) as client:
        yield client


@pytest.fixture
def add(client):
    def add(path, *tags):
        return client.post("/bookmarks", json={"url": f"https://example.com/{path}", "title": path, "tags": tags})

    return add
```

`test_bookmarks.py`:

```python
import asyncio

import pytest
from pydantic import ValidationError
from sqlalchemy import event

from bookmarks.api import get_link_checker
from bookmarks.config import Settings


@pytest.mark.parametrize("header", ["", "Bearer sai", "Bearer ", "bearer token có dấu"])
def test_every_route_needs_the_token(client, header):
    for method, path in (("GET", "/bookmarks"), ("POST", "/bookmarks"), ("POST", "/bookmarks/check")):
        assert client.request(method, path, json={}, headers={"Authorization": header.encode()}).status_code == 401


def test_short_token_stops_the_start():
    with pytest.raises(ValidationError, match="api_token"):
        Settings(_env_file=None, api_token="short")


def test_add_sorts_and_deduplicates_tags(add):
    response = add("a", "web", "api", "web")
    assert response.status_code == 201
    assert response.json() == {"id": 1, "url": "https://example.com/a", "title": "a", "tags": ["api", "web"]}


def test_tags_are_shared_between_bookmarks(add, client):
    add("a", "web")
    assert add("b", "web", "sql").status_code == 201
    assert [item["title"] for item in client.get("/bookmarks?tag=web").json()] == ["b", "a"]
    assert [item["title"] for item in client.get("/bookmarks?tag=sql").json()] == ["b"]
    assert client.get("/bookmarks?tag=none").json() == []


def test_duplicate_url(add, client):
    add("a")
    assert add("a", "new").status_code == 409
    assert len(client.get("/bookmarks").json()) == 1


@pytest.mark.parametrize("body", [
    {"url": "javascript:alert(1)", "title": "x"},
    {"url": "https://example.com", "title": " "},
    {"url": "https://example.com", "title": "x", "tags": ["Có Dấu"]},
    {"url": "https://example.com", "title": "x", "tags": ["a", "b", "c"]},
])
def test_rejects_bad_input(client, body):
    assert client.post("/bookmarks", json=body).status_code == 422
    assert client.get("/bookmarks").json() == []


def test_listing_uses_a_fixed_number_of_queries(app, add, client):
    for n in range(10):
        add(str(n), f"t{n}")
    queries = []
    event.listen(app.state.engine, "before_cursor_execute", lambda *args: queries.append(args[2]))
    assert len(client.get("/bookmarks").json()) == 10
    assert len(queries) == 2


def test_check_links(app, add, client):
    async def checker(url):
        if url.endswith("slow"):
            await asyncio.sleep(5)
        return url.endswith("ok")

    app.dependency_overrides[get_link_checker] = lambda: checker
    for path in ("ok", "dead", "slow"):
        add(path)
    assert client.post("/bookmarks/check").json() == {
        "https://example.com/slow": None, "https://example.com/dead": False, "https://example.com/ok": True,
    }
```

Bài 4: test rằng Minh đọc hoặc xóa bookmark của Lan thì nhận 404, vì trả 403 là tiết lộ rằng nó tồn tại.

Chạy thật: đặt `BOOKMARKS_API_TOKEN`, rồi viết một file `main.py` có `app = create_app(Settings())` và chạy `uvicorn main:app`.

# Lỗi hay gặp

1. **Máy chủ gọi tới địa chỉ do người dùng nhập (SSRF).** Ai đó lưu `http://169.254.169.254/...` hoặc `http://localhost:8001/admin`, và máy chủ của bạn ngoan ngoãn gọi vào mạng nội bộ. Ở đây chỉ chủ nhân có token nên rủi ro thấp. Với API công khai, phải chặn các dải IP nội bộ sau khi phân giải tên miền; `HttpUrl` không làm việc đó.
2. **Tạo `Tag` mới mà không tìm cái cũ.** Bookmark thứ hai có nhãn `web` sẽ hỏng vì trùng tên. `test_tags_are_shared_between_bookmarks` canh lỗi này.
3. **Bắt mọi `IntegrityError` thành "trùng địa chỉ".** Hai request cùng tạo một nhãn mới cũng gây lỗi này. Bài này chấp nhận; hệ thống bận rộn thì thử lại một lần.
4. **Gọi thẳng `service.list` trong endpoint `async`.** Nó chặn vòng lặp sự kiện (bài 014).
5. **Hiển thị địa chỉ `javascript:` thành liên kết.** Bấm vào là chạy mã. `HttpUrl` chỉ nhận `http` và `https`.

# Tóm tắt

- `create_app(settings)` ghép mọi phần; test đưa cấu hình riêng.
- Bảo vệ ở mức router, so token bằng `compare_digest`.
- Nghiệp vụ ném lỗi riêng, tầng API đổi sang mã HTTP.
- Test đếm số câu truy vấn để chặn N+1.
- Mọi lời gọi ra ngoài đều thay được và có giới hạn thời gian.

Bài tiếp theo: `018-auth-oauth2-jwt` (bậc L3), nhiều người dùng, mật khẩu và JWT.
