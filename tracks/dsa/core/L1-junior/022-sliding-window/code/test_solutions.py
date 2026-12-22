import random

from longest_unique import longest_unique
from we_do_profit import max_profit
from you_do_1_fixed import max_sum
from you_do_2_shortest import shortest
from you_do_3_two_kinds import longest_two_kinds

rng = random.Random(22)
for _ in range(2000):
    n = rng.randint(1, 9)
    numbers = [rng.randint(1, 5) for _ in range(n)]
    parts = [numbers[i:j] for i in range(n) for j in range(i + 1, n + 1)]
    k, target = rng.randint(1, n), rng.randint(1, 25)
    assert longest_unique("".join(map(str, numbers))) == max(len(p) for p in parts if len(set(p)) == len(p))
    assert max_profit(numbers) == max(p[-1] - p[0] for p in parts)
    assert max_sum(numbers, k) == max(sum(p) for p in parts if len(p) == k)
    assert shortest(numbers, target) == min((len(p) for p in parts if sum(p) >= target), default=0)
    assert longest_two_kinds(numbers) == max(len(p) for p in parts if len(set(p)) <= 2)
print("OK")
