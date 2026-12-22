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
