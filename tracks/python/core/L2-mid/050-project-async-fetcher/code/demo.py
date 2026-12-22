import asyncio
import time

from fake_api import FakeApi
from fetcher import Fetcher

NAMES = [f"page-{number}" for number in range(20)]


async def timed(label, awaitable):
    start = time.perf_counter()
    result = await awaitable
    print(f"{label}: about {time.perf_counter() - start:.1f}s")
    return result


async def one_by_one(api):
    return [await api.get(name) for name in NAMES]


async def main():
    await timed("one by one      ", one_by_one(FakeApi()))
    await timed("limit 20        ", Fetcher(FakeApi().get, limit=20).fetch_all(NAMES))

    api = FakeApi(broken={"page-3"}, flaky={"page-7"})
    results = await Fetcher(api.get, limit=5).fetch_all(NAMES)
    print("busiest moment:", api.busiest, "calls at once")
    print("failed:", [result for result in results if result.error])
    print("needed a retry:", [result.name for result in results if result.attempts > 1 and not result.error])


asyncio.run(main())
