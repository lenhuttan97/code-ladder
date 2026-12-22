import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def fetch(name, seconds):
    time.sleep(seconds)
    if name == "bad":
        raise ConnectionError("server refused")
    return f"{name}: ok"


jobs = {"slow": 0.3, "bad": 0.15, "fast": 0.01}

with ThreadPoolExecutor(max_workers=3) as pool:
    futures = {pool.submit(fetch, name, seconds): name for name, seconds in jobs.items()}
    for future in as_completed(futures):
        try:
            print(future.result())
        except ConnectionError as error:
            print(f"{futures[future]}: failed, {error}")
