import random
from bisect import bisect_left

from search import search
from we_do_matrix import search_matrix
from you_do_1_insert import insert_position
from you_do_2_rotated_min import rotated_min
from you_do_3_speed import slowest_speed

rng = random.Random(21)
for _ in range(1500):
    numbers = sorted(rng.sample(range(40), rng.randint(1, 12)))
    turn = rng.randrange(len(numbers))
    assert rotated_min(numbers[turn:] + numbers[:turn]) == numbers[0]
    for target in range(-1, 41, 3):
        assert search(numbers, target) == (numbers.index(target) if target in numbers else -1)
        assert insert_position(numbers, target) == bisect_left(numbers, target)
    rows, columns = rng.randint(1, 4), rng.randint(1, 5)
    flat = sorted(rng.sample(range(50), rows * columns))
    matrix = [flat[r * columns : (r + 1) * columns] for r in range(rows)]
    assert all(search_matrix(matrix, target) == (target in flat) for target in range(50))
    piles = [rng.randint(1, 9) for _ in range(rng.randint(1, 4))]
    hours = rng.randint(len(piles), 20)
    slow = next(k for k in range(1, 10) if sum(-(-p // k) for p in piles) <= hours)
    assert slowest_speed(piles, hours) == slow
print("OK")
