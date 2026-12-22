"""Compare with the standard library on every small case and random arrays."""
import random
from bisect import bisect_left

from binary_search import binary_search
from we_do_lower_bound import lower_bound, search_recursive

rng = random.Random(12)
for _ in range(3000):
    items = sorted(rng.randrange(15) for _ in range(rng.randrange(9)))
    for target in range(-1, 16):
        assert lower_bound(items, target) == bisect_left(items, target)
        for found in (binary_search(items, target), search_recursive(items, target, 0, len(items) - 1)):
            assert (found == -1) == (target not in items)
            assert found == -1 or items[found] == target
print("OK")
