import asyncio


async def add(a, b):
    return a + b


coroutine = add(2, 3)
print(type(coroutine).__name__)
print(asyncio.run(coroutine))
