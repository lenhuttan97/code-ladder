import tracemalloc
from functools import cache


@cache
def report(order_id):
    return "x" * 10_000


tracemalloc.start()
for order_id in range(1000):
    report(order_id)
print("kept after the loop:", tracemalloc.get_traced_memory()[0] // 1_000_000, "MB or more")
print("entries:", report.cache_info().currsize)
report.cache_clear()
print("after cache_clear:", tracemalloc.get_traced_memory()[0] // 1_000_000, "MB")
