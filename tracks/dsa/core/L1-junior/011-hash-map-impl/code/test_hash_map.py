"""Compare with dict on random operations."""
import random

from we_do_remove import RemovableHashMap

rng = random.Random(11)
table, expected = RemovableHashMap(), {}
for step in range(20_000):
    key = rng.randrange(-300, 300)
    if rng.random() < 0.6:
        table.put(key, step)
        expected[key] = step
    elif key in expected:
        assert table.remove(key) == expected.pop(key)
    else:
        try:
            table.remove(key)
        except KeyError:
            continue
        raise AssertionError(key)
    assert len(table) == len(expected)
    assert table.get(key) == expected.get(key)
assert dict(table.items()) == expected and len(table.items()) == len(expected)
print("OK")
