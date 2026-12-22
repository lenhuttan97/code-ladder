"""Compare one process, threads and processes on CPU work, then show the cost of moving data."""
import multiprocessing
import time
from multiprocessing.pool import ThreadPool

from primes import count_primes, split


def timed(label, action):
    start = time.perf_counter()
    action()
    print(f"{label:<30}{time.perf_counter() - start:.3f}s")


def add_one(n):
    return n + 1


if __name__ == "__main__":
    jobs = split(600_000, 32)
    with multiprocessing.Pool(4) as pool, ThreadPool(4) as threads:
        pool.map(add_one, range(4))
        timed("primes, 1 process", lambda: list(map(count_primes, jobs)))
        timed("primes, 4 threads", lambda: threads.map(count_primes, jobs))
        timed("primes, 4 processes", lambda: pool.map(count_primes, jobs))
        numbers = range(20_000)
        timed("n + 1, 1 process", lambda: list(map(add_one, numbers)))
        timed("n + 1, 4 processes, chunk 1", lambda: pool.map(add_one, numbers, chunksize=1))
        timed("n + 1, 4 processes, chunk 500", lambda: pool.map(add_one, numbers, chunksize=500))
