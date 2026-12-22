import threading
import time


def count(n):
    while n:
        n -= 1


N = 8_000_000
start = time.perf_counter()
count(N)
count(N)
one_by_one = time.perf_counter() - start

start = time.perf_counter()
threads = [threading.Thread(target=count, args=(N,)) for _ in range(2)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
two_threads = time.perf_counter() - start
print(f"one by one {one_by_one:.2f}s, two threads {two_threads:.2f}s")
