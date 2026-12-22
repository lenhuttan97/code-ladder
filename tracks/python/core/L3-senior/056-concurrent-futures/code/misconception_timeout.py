import time
from concurrent.futures import ThreadPoolExecutor

finished = []


def slow():
    time.sleep(0.3)
    finished.append("work")


start = time.perf_counter()
with ThreadPoolExecutor() as pool:
    future = pool.submit(slow)
    try:
        future.result(timeout=0.05)
    except TimeoutError:
        print("gave up waiting; cancelled:", future.cancel())
print("the pool still waited:", time.perf_counter() - start > 0.25, finished)
