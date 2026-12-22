import asyncio
import time


async def make_tea(name, seconds):
    print(f"{name}: start")
    await asyncio.sleep(seconds)
    print(f"{name}: done")
    return f"{name} ready"


async def one_by_one():
    return [await make_tea("A", 0.1), await make_tea("B", 0.1)]


async def together():
    return await asyncio.gather(make_tea("A", 0.1), make_tea("B", 0.1))


for plan in (one_by_one, together):
    start = time.perf_counter()
    result = asyncio.run(plan())
    print(f"{plan.__name__}: {result} in about {time.perf_counter() - start:.1f}s\n")
