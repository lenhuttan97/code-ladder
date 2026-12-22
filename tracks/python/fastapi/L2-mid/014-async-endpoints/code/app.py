# module: three ways to wait
import asyncio
import time

from fastapi import FastAPI

app = FastAPI()
WAIT = 0.2


@app.get("/async-good")
async def async_good() -> str:
    await asyncio.sleep(WAIT)
    return "ok"


@app.get("/async-bad")
async def async_bad() -> str:
    time.sleep(WAIT)
    return "ok"


@app.get("/plain-def")
def plain_def() -> str:
    time.sleep(WAIT)
    return "ok"


@app.get("/async-with-thread")
async def async_with_thread() -> str:
    return await asyncio.to_thread(plain_def)
