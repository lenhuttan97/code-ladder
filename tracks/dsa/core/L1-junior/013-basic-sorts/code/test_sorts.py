"""Compare every sort with sorted(); check stability where it is promised."""
import random

from sorts import insertion_sort, merge_sort, selection_sort
from we_do_quick_sort import quick_sort

rng = random.Random(13)
for _ in range(2000):
    items = [rng.randrange(20) for _ in range(rng.randrange(12))]
    expected = sorted(items)
    copies = [items[:] for _ in range(3)]
    selection_sort(copies[0])
    insertion_sort(copies[1])
    quick_sort(copies[2], 0, len(items) - 1)
    assert copies == [expected] * 3
    assert merge_sort(items) == expected


class Row:
    def __init__(self, key, order):
        self.key, self.order = key, order

    def __lt__(self, other):
        return self.key < other.key

    def __le__(self, other):
        return self.key <= other.key


for _ in range(500):
    rows = [Row(rng.randrange(4), i) for i in range(10)]
    stable = [(r.key, r.order) for r in sorted(rows, key=lambda r: r.key)]
    assert [(r.key, r.order) for r in merge_sort(rows)] == stable
    insertion_sort(rows)
    assert [(r.key, r.order) for r in rows] == stable
print("OK")
