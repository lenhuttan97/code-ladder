import random
import unittest
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb

from solutions import (change, find_target_sum_ways, is_interleave, longest_common_subsequence,
                       longest_increasing_path, max_profit_with_cooldown, min_distance, num_distinct, unique_paths)


def subsequences(text):
    return ["".join(p) for size in range(len(text) + 1) for p in combinations(text, size)]


def edit_distance_by_search(a, b):
    """Shortest number of edits, found by trying every single edit level by level."""
    level, seen, steps = {a}, {a}, 0
    while b not in level:
        steps += 1
        following = set()
        for word in level:
            for i in range(len(word) + 1):
                following.add(word[:i] + word[i + 1:])
                for char in "ab":
                    following.add(word[:i] + char + word[i:])
                    following.add(word[:i] + char + word[i + 1:])
        level = {w for w in following if len(w) <= 4} - seen
        seen |= level
    return steps


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(52)

    def text(self, largest, letters="ab"):
        return "".join(self.rng.choices(letters, k=self.rng.randint(0, largest)))

    def test_grid(self):
        for rows, columns in product(range(1, 7), repeat=2):
            self.assertEqual(unique_paths(rows, columns), comb(rows + columns - 2, rows - 1))

    def test_two_strings(self):
        for _ in range(200):
            a, b = self.text(7, "abc"), self.text(7, "abc")
            common = set(subsequences(a)) & set(subsequences(b))
            self.assertEqual(longest_common_subsequence(a, b), max(map(len, common)))
            t = self.text(3)
            self.assertEqual(num_distinct(a, t), Counter(subsequences(a))[t])
        for _ in range(60):
            a, b = self.text(4), self.text(4)
            self.assertEqual(min_distance(a, b), edit_distance_by_search(a, b))

    def test_interleave(self):
        def merges(a, b):
            if not a or not b:
                return {a + b}
            return {a[0] + m for m in merges(a[1:], b)} | {b[0] + m for m in merges(a, b[1:])}

        for _ in range(200):
            a, b = self.text(4), self.text(4)
            c = "".join(self.rng.choices("ab", k=len(a) + len(b)))
            self.assertEqual(is_interleave(a, b, c), c in merges(a, b))
            self.assertFalse(is_interleave(a, b, c + "a"))

    def test_counting(self):
        for _ in range(200):
            coins = self.rng.sample(range(1, 6), self.rng.randint(1, 3))
            amount = self.rng.randint(0, 10)
            choices = product(*(range(amount // coin + 1) for coin in coins))
            self.assertEqual(change(amount, coins), sum(sum(n * c for n, c in zip(p, coins)) == amount for p in choices))
            nums = [self.rng.randint(0, 4) for _ in range(self.rng.randint(1, 6))]
            target = self.rng.randint(-6, 6)
            signs = product((1, -1), repeat=len(nums))
            self.assertEqual(find_target_sum_ways(nums, target),
                             sum(sum(s * v for s, v in zip(p, nums)) == target for p in signs))

    def test_cooldown(self):
        for _ in range(200):
            prices = [self.rng.randint(1, 9) for _ in range(self.rng.randint(0, 8))]

            @cache
            def best(day):
                if day >= len(prices):
                    return 0
                return max([best(day + 1)] + [prices[sell] - prices[day] + best(sell + 2)
                                              for sell in range(day + 1, len(prices))])

            self.assertEqual(max_profit_with_cooldown(prices), best(0))

    def test_increasing_path(self):
        for _ in range(100):
            rows, columns = self.rng.randint(1, 3), self.rng.randint(1, 3)
            matrix = [[self.rng.randint(0, 6) for _ in range(columns)] for _ in range(rows)]

            def walk(row, column):
                return 1 + max((walk(r, c) for r in range(rows) for c in range(columns)
                                if abs(r - row) + abs(c - column) == 1 and matrix[r][c] > matrix[row][column]), default=0)

            self.assertEqual(longest_increasing_path(matrix), max(walk(r, c) for r in range(rows) for c in range(columns)))


if __name__ == "__main__":
    unittest.main()
