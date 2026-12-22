import random
import unittest
from functools import cache
from itertools import combinations

from lcs import lcs_one_row, lcs_table, lcs_top_down, read_back
from misconceptions import knapsack
from solutions import best_time_with_cooldown, min_path_sum, rob


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(1)

    def numbers(self, longest=8):
        return [self.rng.randint(1, 9) for _ in range(self.rng.randint(1, longest))]

    def test_lcs_versions_agree(self):
        for _ in range(200):
            a, b = ("".join(self.rng.choices("abc", k=self.rng.randrange(9))) for _ in range(2))
            expected = lcs_top_down(a, b)[0]
            self.assertEqual(lcs_table(a, b)[-1][-1], expected)
            self.assertEqual(lcs_one_row(a, b), expected)
            self.assertEqual(len(read_back(a, b)), expected)

    def test_knapsack(self):
        for _ in range(200):
            weights = self.numbers(6)
            values = [self.rng.randint(1, 9) for _ in weights]
            capacity = self.rng.randint(0, 20)
            items = range(len(weights))
            best = max(sum(values[i] for i in group) for size in range(len(weights) + 1)
                       for group in combinations(items, size) if sum(weights[i] for i in group) <= capacity)
            self.assertEqual(knapsack(weights, values, capacity), best)

    def test_min_path_sum(self):
        self.assertEqual(min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]), 7)
        self.assertEqual(min_path_sum([[1, 2, 3], [4, 5, 6]]), 12)

    def test_rob(self):
        for _ in range(200):
            houses = self.numbers()
            best = max(sum(houses[i] for i in group) for size in range(len(houses) + 1)
                       for group in combinations(range(len(houses)), size)
                       if all(b - a > 1 for a, b in zip(group, group[1:])))
            self.assertEqual(rob(houses), best)

    def test_cooldown(self):
        for _ in range(200):
            prices = self.numbers()

            @cache
            def best(day, bought):
                if day >= len(prices):
                    return 0
                wait = best(day + 1, bought)
                if bought is None:
                    return max(wait, best(day + 1, prices[day]))
                return max(wait, prices[day] - bought + best(day + 2, None))

            self.assertEqual(best_time_with_cooldown(prices), best(0, None))


unittest.main()
