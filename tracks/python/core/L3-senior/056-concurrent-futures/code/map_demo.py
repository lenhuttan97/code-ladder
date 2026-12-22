import time
from concurrent.futures import ThreadPoolExecutor


def fetch(seconds):
    time.sleep(seconds)
    return seconds


with ThreadPoolExecutor() as pool:
    print(list(pool.map(fetch, [0.2, 0.01, 0.1])))
