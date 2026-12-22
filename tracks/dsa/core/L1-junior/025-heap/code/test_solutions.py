import random
from functools import cache

from kth_largest import KthLargest
from we_do_stones import last_stone
from you_do_2_ropes import join_cost
from you_do_3_merge_streams import merge_streams

rng = random.Random(25)


def slow_last_stone(stones):
    stones = list(stones)
    while len(stones) > 1:
        stones.sort()
        gap = stones.pop() - stones.pop()
        if gap:
            stones.append(gap)
    return stones[0] if stones else 0


@cache
def slow_join(ropes):
    if len(ropes) <= 1:
        return 0
    return min(
        ropes[i] + ropes[j] + slow_join(tuple(sorted(ropes[:i] + ropes[i + 1 : j] + ropes[j + 1 :] + (ropes[i] + ropes[j],))))
        for i in range(len(ropes)) for j in range(i + 1, len(ropes))
    )


for _ in range(1000):
    k = rng.randint(1, 4)
    seen = [rng.randrange(10) for _ in range(rng.randint(k, 6))]
    stream = KthLargest(k, seen)
    for _ in range(5):
        seen.append(rng.randrange(10))
        assert stream.add(seen[-1]) == sorted(seen)[-k]
    assert last_stone(seen) == slow_last_stone(seen)
    streams = [sorted(rng.randrange(9) for _ in range(rng.randrange(4))) for _ in range(4)]
    assert merge_streams(streams) == sorted(sum(streams, []))
for _ in range(100):
    ropes = tuple(sorted(rng.randint(1, 9) for _ in range(rng.randint(1, 5))))
    assert join_cost(ropes) == slow_join(ropes)
print("OK")
