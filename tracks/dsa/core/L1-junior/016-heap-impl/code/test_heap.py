"""Compare with heapq and check the heap rule after every operation."""
import heapq
import random

from min_heap import MinHeap
from we_do_heapify import heapify, k_smallest
from you_do_1_is_heap import is_min_heap

rng = random.Random(16)
heap, expected = MinHeap(), []
for _ in range(5000):
    if expected and rng.random() < 0.48:
        assert heap.pop() == heapq.heappop(expected)
    else:
        value = rng.randrange(50)
        heap.push(value)
        heapq.heappush(expected, value)
    assert len(heap) == len(expected) and is_min_heap(heap.items)
for _ in range(500):
    values = [rng.randrange(30) for _ in range(rng.randrange(1, 15))]
    k = rng.randint(1, len(values))
    assert is_min_heap(heapify(values).items)
    assert k_smallest(values, k) == sorted(values)[:k]
print("OK")
