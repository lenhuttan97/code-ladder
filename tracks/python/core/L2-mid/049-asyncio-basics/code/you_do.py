"""Solutions for the exercises."""
import asyncio


async def with_default(awaitable, seconds, default):
    try:
        async with asyncio.timeout(seconds):
            return await awaitable
    except TimeoutError:
        return default


async def retry(make_call, times, delay=0.01):
    for attempt in range(1, times + 1):
        try:
            return await make_call()
        except ConnectionError:
            if attempt == times:
                raise
            await asyncio.sleep(delay * 2 ** (attempt - 1))


async def run_blocking(function, *args):
    """Run a blocking function without stopping the event loop."""
    return await asyncio.to_thread(function, *args)
