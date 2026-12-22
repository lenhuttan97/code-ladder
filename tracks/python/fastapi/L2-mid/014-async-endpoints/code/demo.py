import asyncio
import time

import httpx

from app import app


async def main():
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app), base_url="http://test") as client:
        for path in ("/async-good", "/async-bad", "/plain-def", "/async-with-thread"):
            start = time.perf_counter()
            await asyncio.gather(*(client.get(path) for _ in range(5)))
            print(f"{path:20} 5 requests, 0.2s each: about {time.perf_counter() - start:.1f}s")


asyncio.run(main())
