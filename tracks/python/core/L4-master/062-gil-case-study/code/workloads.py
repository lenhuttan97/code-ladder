# module: three kinds of work and four ways to run them.
import asyncio
import hashlib
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

JOBS = 8
BLOCK = bytes(100_000_000)


def score_text(seed):
    """Pure Python CPU work, like parsing or scoring."""
    total = seed
    for number in range(8_000_000):
        total = (total * 31 + number) % 1_000_003
    return total


def hash_file(seed):
    """CPU work inside a C library that releases the GIL."""
    return hashlib.sha256(BLOCK).hexdigest()


def call_api(seed):
    """Waiting for a server."""
    time.sleep(0.1)
    return seed


async def call_api_async(seed):
    await asyncio.sleep(0.1)
    return seed


def one_by_one(work):
    return [work(seed) for seed in range(JOBS)]


def threads(work):
    with ThreadPoolExecutor(4) as pool:
        return list(pool.map(work, range(JOBS)))


def processes(work):
    with ProcessPoolExecutor(4) as pool:
        return list(pool.map(work, range(JOBS)))


def event_loop(work):
    async def main():
        return await asyncio.gather(*(work(seed) for seed in range(JOBS)))

    return asyncio.run(main())
