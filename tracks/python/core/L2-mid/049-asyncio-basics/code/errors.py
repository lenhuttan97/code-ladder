import asyncio


async def fetch(name, seconds, fail=False):
    await asyncio.sleep(seconds)
    if fail:
        raise ConnectionError(name)
    return name


async def main():
    results = await asyncio.gather(fetch("a", 0.01), fetch("b", 0.01, fail=True), return_exceptions=True)
    print("collected:", results)

    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(fetch("slow", 5))
            group.create_task(fetch("bad", 0.01, fail=True))
    except* ConnectionError as errors:
        print("group failed:", errors.exceptions)

    try:
        async with asyncio.timeout(0.05):
            await fetch("too slow", 5)
    except TimeoutError:
        print("timed out")


asyncio.run(main())
