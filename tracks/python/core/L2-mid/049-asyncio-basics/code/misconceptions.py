import asyncio
import time
import warnings


async def save():
    return "saved"


async def forgot_await():
    result = save()
    print("without await:", type(result).__name__)
    result.close()


asyncio.run(forgot_await())


async def blocking(seconds):
    time.sleep(seconds)


async def main():
    start = time.perf_counter()
    await asyncio.gather(blocking(0.1), blocking(0.1), blocking(0.1))
    print(f"time.sleep blocks everyone: about {time.perf_counter() - start:.1f}s")

    start = time.perf_counter()
    for task in [asyncio.sleep(0.1), asyncio.sleep(0.1), asyncio.sleep(0.1)]:
        await task
    print(f"await in a loop is still one by one: about {time.perf_counter() - start:.1f}s")

    try:
        asyncio.run(save())
    except RuntimeError as error:
        print("RuntimeError:", error)


warnings.simplefilter("ignore")
asyncio.run(main())
