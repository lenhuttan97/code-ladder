"""Compare with brute force."""
import math
import random
from itertools import product

from climb_stairs import climb_memo, climb_recursive, climb_table, climb_two_variables
from we_do_min_cost import min_cost
from you_do_1_three_steps import climb_three
from you_do_2_coins import fewest_coins
from you_do_3_grid_paths import count_paths

for n in range(1, 12):
    slow = sum(sum(steps) == n for size in range(n + 1) for steps in product((1, 2), repeat=size))
    assert climb_recursive(n) == climb_memo(n) == climb_table(n) == climb_two_variables(n) == slow
for n in range(1, 8):
    assert climb_three(n) == sum(sum(steps) == n for size in range(n + 1) for steps in product((1, 2, 3), repeat=size))
for rows in range(1, 7):
    for columns in range(1, 7):
        assert count_paths(rows, columns) == math.comb(rows + columns - 2, rows - 1)

rng = random.Random(26)


def slow_cost(cost, i):
    return 0 if i >= len(cost) else cost[i] + min(slow_cost(cost, i + 1), slow_cost(cost, i + 2))


def slow_coins(coins, amount):
    if amount == 0:
        return 0
    options = [slow_coins(coins, amount - c) for c in coins if c <= amount]
    return 1 + min((o for o in options if o >= 0), default=-2)


for _ in range(500):
    cost = [rng.randrange(20) for _ in range(rng.randint(2, 9))]
    assert min_cost(cost) == min(slow_cost(cost, 0), slow_cost(cost, 1))
for _ in range(60):
    coins, amount = rng.sample(range(2, 8), 3), rng.randrange(14)
    assert fewest_coins(coins, amount) == slow_coins(coins, amount)
print("OK")
