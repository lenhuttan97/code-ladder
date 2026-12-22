"""Compare with list on random operations."""
import random

from we_do_pop import ShrinkingArray
from you_do_2_remove import RemovableArray

rng = random.Random(8)
for cls in (ShrinkingArray, RemovableArray):
    array, expected = cls(), []
    for step in range(3000):
        if expected and rng.random() < 0.45:
            if cls is ShrinkingArray:
                assert array.pop() == expected.pop()
            else:
                index = rng.randrange(len(expected))
                assert array.remove_at(index) == expected.pop(index)
        else:
            index = rng.randint(0, len(expected))
            array.insert(index, step)
            expected.insert(index, step)
        assert [array.get(i) for i in range(len(array))] == expected
for index in (-1, len(array)):
    try:
        array.get(index)
    except IndexError:
        continue
    raise AssertionError(index)
print("OK")
