import time
from concurrent.futures import ProcessPoolExecutor


def double(number):
    return number * 2


if __name__ == "__main__":
    numbers = range(5_000)
    start = time.perf_counter()
    plain = [double(number) for number in numbers]
    plain_time = time.perf_counter() - start

    with ProcessPoolExecutor(4) as pool:
        start = time.perf_counter()
        assert list(pool.map(double, numbers)) == plain
        pool_time = time.perf_counter() - start
    print("process pool is slower than a plain loop:", pool_time > 20 * plain_time)
