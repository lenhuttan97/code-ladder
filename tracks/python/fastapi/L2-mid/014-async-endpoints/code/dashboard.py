# module: call several services at once
import asyncio
from collections.abc import Awaitable, Callable
from typing import Annotated

from fastapi import Depends, FastAPI

Fetch = Callable[[str], Awaitable[str]]
app = FastAPI()


async def fetch_from_network(name: str) -> str:
    raise NotImplementedError("replace with httpx.AsyncClient in a real app")


def get_fetch() -> Fetch:
    return fetch_from_network


async def with_fallback(call: Awaitable[str], seconds: float) -> str | None:
    try:
        async with asyncio.timeout(seconds):
            return await call
    except (TimeoutError, ConnectionError):
        return None


@app.get("/dashboard")
async def dashboard(fetch: Annotated[Fetch, Depends(get_fetch)]) -> dict[str, str | None]:
    names = ("weather", "news", "stocks")
    values = await asyncio.gather(*(with_fallback(fetch(name), 0.1) for name in names))
    return dict(zip(names, values, strict=True))
