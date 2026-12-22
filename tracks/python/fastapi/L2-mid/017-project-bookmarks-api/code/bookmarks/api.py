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
