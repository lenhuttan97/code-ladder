---
title: "Mini-project: API ghi chú có database và phân trang"
track: python/fastapi
level: L2
prereqs:
  - tracks/python/fastapi/L2-mid/008-pydantic-validation
  - tracks/python/fastapi/L2-mid/009-dependency-injection
  - tracks/python/fastapi/L2-mid/010-sqlalchemy-orm
  - tracks/python/fastapi/L2-mid/011-fastapi-database
  - tracks/python/fastapi/L2-mid/012-alembic-migrations
status: verified
scene3d: null
sources:
  - https://fastapi.tiangolo.com/tutorial/sql-databases/
  - https://fastapi.tiangolo.com/tutorial/bigger-applications/
  - https://fastapi.tiangolo.com/tutorial/body-updates/
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chia một API thành các tầng: đường dẫn, dịch vụ, model, schema.
2. Viết `PATCH` chỉ sửa những trường được gửi lên.
3. Phân trang có tổng số, thứ tự cố định và giới hạn trên.
4. Test qua HTTP trên cơ sở dữ liệu được dựng bằng chính migration.

# Giải thích

Dự án ghép bài 008 tới 012. Yêu cầu: tạo, xem, tìm, sửa, xóa ghi chú; ghi chú được ghim nằm trên cùng.

## Bốn file, bốn việc

```text
notes/
├─ api.py       HTTP: đường dẫn, mã trạng thái, dependency
├─ service.py   việc cần làm; không biết gì về HTTP
├─ models.py    bảng (SQLAlchemy)
└─ schemas.py   dữ liệu vào và ra (Pydantic)
```

Quy tắc: `service.py` không nhập gì từ FastAPI. Nó ném `NoteNotFound`; việc đổi thành 404 thuộc về `api.py`. Nhờ vậy dịch vụ dùng lại được trong một script hay một công việc nền.

## Phân trang cần ba thứ

- **Thứ tự cố định**, kết thúc bằng một cột duy nhất (`id`). Thiếu nó, một ghi chú có thể xuất hiện ở hai trang.
- **Giới hạn trên** cho `limit`. Không có thì ai đó gửi `limit=10000000`.
- **Tổng số**, để giao diện biết còn bao nhiêu trang.

# Ví dụ

Cài thư viện của bài trong một môi trường ảo: `pip install -r requirements.txt`. Rồi chạy tất cả bằng `bash run.sh`.

## Ví dụ mẫu (I Do)

`service.py`:

```python
from collections.abc import Sequence
from datetime import datetime

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from notes.models import Note


class NoteNotFound(Exception):
    pass


class NoteService:
    def __init__(self, session: Session) -> None:
        self._session = session

    def create(self, values: dict[str, object], now: datetime) -> Note:
        note = Note(**values, created_at=now)
        self._session.add(note)
        self._session.commit()
        return note

    def get(self, note_id: int) -> Note:
        note = self._session.get(Note, note_id)
        if note is None:
            raise NoteNotFound(note_id)
        return note

    def list(self, text: str | None, limit: int, offset: int) -> tuple[Sequence[Note], int]:
        matches = select(Note)
        if text:
            matches = matches.where(or_(
                Note.title.icontains(text, autoescape=True), Note.body.icontains(text, autoescape=True)
            ))
        total = self._session.scalar(select(func.count()).select_from(matches.subquery())) or 0
        page = matches.order_by(Note.pinned.desc(), Note.id.desc()).limit(limit).offset(offset)
        return self._session.scalars(page).all(), total

    def update(self, note_id: int, changes: dict[str, object]) -> Note:
        note = self.get(note_id)
        for name, value in changes.items():
            setattr(note, name, value)
        self._session.commit()
        return note

    def delete(self, note_id: int) -> None:
        self._session.delete(self.get(note_id))
        self._session.commit()
```

`matches` được dựng một lần, rồi dùng cho cả đếm lẫn lấy trang, nên hai con số không thể lệch điều kiện nhau.

`api.py`:

```python
from collections.abc import AsyncIterator, Iterator
from contextlib import asynccontextmanager
from datetime import UTC, datetime
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Query, Request
from fastapi.responses import JSONResponse
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from notes.models import Note
from notes.schemas import NoteCreate, NoteOut, NotePage, NoteUpdate
from notes.service import NoteNotFound, NoteService

router = APIRouter(prefix="/notes", tags=["notes"])


def get_service(request: Request) -> Iterator[NoteService]:
    with Session(request.app.state.engine) as session:
        yield NoteService(session)


ServiceDep = Annotated[NoteService, Depends(get_service)]


@router.post("", status_code=201, response_model=NoteOut)
def create_note(data: NoteCreate, service: ServiceDep) -> Note:
    return service.create(data.model_dump(), datetime.now(UTC))


@router.get("")
def list_notes(
    service: ServiceDep,
    q: Annotated[str | None, Query(max_length=100)] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> NotePage:
    notes, total = service.list(q, limit, offset)
    return NotePage(items=[NoteOut.model_validate(note) for note in notes], total=total, limit=limit, offset=offset)


@router.get("/{note_id}", response_model=NoteOut)
def get_note(note_id: int, service: ServiceDep) -> Note:
    return service.get(note_id)


@router.patch("/{note_id}", response_model=NoteOut)
def update_note(note_id: int, data: NoteUpdate, service: ServiceDep) -> Note:
    return service.update(note_id, data.model_dump(exclude_unset=True))


@router.delete("/{note_id}", status_code=204)
def delete_note(note_id: int, service: ServiceDep) -> None:
    service.delete(note_id)


def note_not_found(request: Request, error: Exception) -> JSONResponse:
    return JSONResponse({"detail": f"không có ghi chú {error}"}, status_code=404)


def create_app(database_url: str = "sqlite:///notes.db") -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        app.state.engine = create_engine(database_url)
        yield
        app.state.engine.dispose()

    app = FastAPI(title="Notes", lifespan=lifespan)
    app.include_router(router)
    app.add_exception_handler(NoteNotFound, note_not_found)
    return app
```

- `add_exception_handler` đổi `NoteNotFound` thành 404 ở **một** chỗ, cho mọi endpoint.
- Thời gian lấy ở tầng ngoài rồi truyền vào dịch vụ, nên dịch vụ dễ test.

## Cùng làm (We Do): PATCH

Người dùng gửi `{"pinned": true}`. Tiêu đề và nội dung phải giữ nguyên:

```python
@router.patch("/{note_id}", response_model=NoteOut)
def update_note(note_id: int, data: NoteUpdate, service: ServiceDep) -> Note:
    return service.update(note_id, data.model_dump(____=True))
```

Gợi ý: `NoteUpdate` có giá trị mặc định cho mọi trường. Làm sao phân biệt "không gửi" với "gửi đúng giá trị mặc định"?

Đáp án: `exclude_unset`. Pydantic nhớ trường nào thật sự được gửi. `schemas.py`:

```python
from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

Title = Annotated[str, Field(min_length=1, max_length=120)]


class NoteCreate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: Title
    body: str = ""
    pinned: bool = False


class NoteUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: Title = "unchanged"
    body: str = ""
    pinned: bool = False


class NoteOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    body: str
    pinned: bool
    created_at: datetime


class NotePage(BaseModel):
    items: list[NoteOut]
    total: int
    limit: int
    offset: int
```

Giá trị mặc định `"unchanged"` không bao giờ được dùng tới; nó chỉ khiến trường thành không bắt buộc mà vẫn từ chối `null`. Viết `Title | None = None` thì client gửi `null` sẽ lọt qua và lỗi ở cơ sở dữ liệu.

## Tự làm (You Do)

1. Viết test cho phân trang: ba trang liên tiếp không trùng, không sót.
2. Tìm `50%` không được trả về mọi ghi chú. Viết test, và xem `autoescape=True` làm gì khi bỏ đi.
3. Thêm nhãn cho ghi chú: bảng `tags`, bảng nối, migration mới, lọc `?tag=`.
4. Đổi phân trang sang dạng con trỏ: `?after_id=120`. Khi nào nó tốt hơn `offset`?

Lời giải bài 1 và 2 cùng các test khác (`test_notes.py`):

```python
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient

from notes.api import create_app


@pytest.fixture
def client(tmp_path):
    url = f"sqlite:///{tmp_path / 'test.db'}"
    config = Config(Path(__file__).parent / "alembic.ini")
    config.set_main_option("sqlalchemy.url", url)
    command.upgrade(config, "head")
    command.check(config)
    with TestClient(create_app(url)) as client:
        yield client


@pytest.fixture
def notes(client):
    for data in ({"title": "Mua trà"}, {"title": "Quan trọng", "pinned": True}, {"title": "Học", "body": "giảm 50%"}):
        assert client.post("/notes", json=data).status_code == 201


def titles(response):
    return [note["title"] for note in response.json()["items"]]


def test_pinned_first_then_newest(client, notes):
    response = client.get("/notes")
    assert titles(response) == ["Quan trọng", "Học", "Mua trà"]
    assert response.json()["total"] == 3


def test_pages_do_not_overlap(client, notes):
    pages = [client.get(f"/notes?limit=2&offset={offset}") for offset in (0, 2, 4)]
    assert [titles(page) for page in pages] == [["Quan trọng", "Học"], ["Mua trà"], []]
    assert {page.json()["total"] for page in pages} == {3}


@pytest.mark.parametrize(("q", "expected"), [("50%", ["Học"]), ("%", ["Học"]), ("mua", ["Mua trà"]), ("xyz", [])])
def test_search(client, notes, q, expected):
    assert titles(client.get("/notes", params={"q": q})) == expected


def test_patch_changes_only_what_was_sent(client, notes):
    updated = client.patch("/notes/3", json={"pinned": True}).json()
    assert (updated["title"], updated["body"], updated["pinned"]) == ("Học", "giảm 50%", True)
    assert client.patch("/notes/3", json={}).json() == updated


@pytest.mark.parametrize("body", [{"title": "  "}, {"title": None}, {"id": 9}, {"title": "x" * 121}])
def test_patch_rejects_bad_input(client, notes, body):
    assert client.patch("/notes/1", json=body).status_code == 422
    assert client.get("/notes/1").json()["title"] == "Mua trà"


def test_delete_then_404(client, notes):
    assert client.delete("/notes/1").status_code == 204
    for response in (client.get("/notes/1"), client.delete("/notes/1"), client.patch("/notes/1", json={"title": "x"})):
        assert (response.status_code, response.json()) == (404, {"detail": "không có ghi chú 1"})


@pytest.mark.parametrize("query", ["limit=0", "limit=101", "offset=-1"])
def test_page_limits(client, query):
    assert client.get(f"/notes?{query}").status_code == 422
```

Fixture dựng bảng bằng `alembic upgrade head` rồi `check`, nên mỗi lần chạy test cũng là một lần kiểm tra migration. Bài 4: với `offset` lớn, cơ sở dữ liệu vẫn phải đi qua mọi hàng bị bỏ; và khi có ghi chú mới chen vào, các trang bị xô lệch.

Chạy thử bằng tay: `alembic upgrade head`, rồi `uvicorn --factory notes.api:create_app --reload`, mở http://localhost:8000/docs.

# Lỗi hay gặp

1. **`model_dump()` không có `exclude_unset` trong `PATCH`.** Sửa tiêu đề làm nội dung bị xóa trắng.
2. **Sắp xếp chỉ theo `pinned`.** Các ghi chú bằng nhau được trả về theo thứ tự tùy ý, và phân trang bị trùng.
3. **Ném `HTTPException` trong tầng dịch vụ.** Gọi từ script thì nhận về một lỗi HTTP vô nghĩa.
4. **Đếm bằng `len(session.scalars(...).all())`.** Tải cả bảng về chỉ để biết một con số.
5. **Test dựng bảng bằng `create_all`.** Test xanh trong khi migration thiếu một cột, và máy chủ hỏng.

# Tóm tắt

- HTTP ở ngoài, nghiệp vụ ở trong; lỗi nghiệp vụ được đổi sang mã HTTP tại một chỗ.
- `PATCH` dùng `exclude_unset`.
- Phân trang: thứ tự duy nhất, giới hạn, tổng số.
- Test chạy trên bảng do migration dựng.

Bài tiếp theo: `014-async-endpoints`, khi nào viết `async def`.
