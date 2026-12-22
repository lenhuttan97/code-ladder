# module used by demo.py and the tests
"""Run many slow calls at once, with a limit, a timeout and retries."""
import asyncio
from dataclasses import dataclass


@dataclass(frozen=True)
class Result:
    name: str
    value: object = None
    error: str | None = None
    attempts: int = 1


class Fetcher:
    def __init__(self, call, limit=5, timeout=1.0, retries=2, delay=0.01):
        self._call = call
        self._slots = asyncio.Semaphore(limit)
        self._timeout = timeout
        self._retries = retries
        self._delay = delay

    async def fetch_all(self, names):
        return await asyncio.gather(*(self._fetch(name) for name in names))

    async def _fetch(self, name):
        attempts = self._retries + 1
        for attempt in range(1, attempts + 1):
            try:
                async with self._slots, asyncio.timeout(self._timeout):
                    return Result(name, await self._call(name), attempts=attempt)
            except (ConnectionError, TimeoutError) as error:
                failure = Result(name, error=type(error).__name__, attempts=attempt)
            if attempt < attempts:
                await asyncio.sleep(self._delay * 2 ** (attempt - 1))
        return failure
