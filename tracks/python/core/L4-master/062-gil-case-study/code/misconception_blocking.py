import asyncio
import time


async def heartbeat(log):
    while True:
        log.append(time.perf_counter())
        await asyncio.sleep(0.01)


async def longest_silence(work):
    log = []
    task = asyncio.create_task(heartbeat(log))
    await asyncio.sleep(0.03)
    await work()
    await asyncio.sleep(0.03)
    task.cancel()
    return max(b - a for a, b in zip(log, log[1:]))


async def blocking():
    time.sleep(0.3)


async def in_a_thread():
    await asyncio.to_thread(time.sleep, 0.3)


for work in (blocking, in_a_thread):
    silence = asyncio.run(longest_silence(work))
    print(f"{work.__name__}: other tasks stopped for {'a long time' if silence > 0.2 else 'almost no time'}")
