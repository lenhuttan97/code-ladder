import fnmatch
import random
import re
import unittest
from itertools import combinations, permutations

from solutions import (is_match, is_match_table, max_coins, min_cut_cost, min_palindrome_cuts, wildcard_match)


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(53)

    def text(self, letters, largest):
        return "".join(self.rng.choices(letters, k=self.rng.randint(0, largest)))

    def test_balloons(self):
        def coins(balloons, order):
            left, total = list(enumerate(balloons)), 0
            for target in order:
                i = next(p for p, (index, _) in enumerate(left) if index == target)
                around = [left[p][1] if 0 <= p < len(left) else 1 for p in (i - 1, i, i + 1)]
                total += around[0] * around[1] * around[2]
                left.pop(i)
            return total

        for _ in range(100):
            balloons = [self.rng.randint(0, 6) for _ in range(self.rng.randint(0, 5))]
            brute = max(coins(balloons, order) for order in permutations(range(len(balloons))))
            self.assertEqual(max_coins(balloons), brute)

    def test_regular_expression(self):
        for _ in range(1500):
            text = self.text("ab", 5)
            pattern = "".join(c + self.rng.choice(["", "", "*"]) for c in self.text("ab.", 4))
            expected = re.fullmatch(pattern, text) is not None
            self.assertEqual(is_match(text, pattern), expected)
            self.assertEqual(is_match_table(text, pattern), expected)

    def test_wildcard(self):
        for _ in range(1500):
            text, pattern = self.text("ab", 5), self.text("ab?*", 5)
            self.assertEqual(wildcard_match(text, pattern), fnmatch.fnmatchcase(text, pattern))

    def test_cut_cost(self):
        def cost(length, order):
            points, total = [0, length], 0
            for cut in order:
                total += min(p for p in points if p > cut) - max(p for p in points if p < cut)
                points.append(cut)
            return total

        for _ in range(100):
            length = self.rng.randint(6, 12)
            cuts = self.rng.sample(range(1, length), self.rng.randint(1, 5))
            self.assertEqual(min_cut_cost(length, cuts), min(cost(length, o) for o in permutations(cuts)))

    def test_palindrome_cuts(self):
        for _ in range(200):
            text = self.text("ab", 7)
            brute = next((size for size in range(len(text)) for cuts in combinations(range(1, len(text)), size)
                          if all(text[i:j] == text[i:j][::-1] for i, j in zip((0, *cuts), (*cuts, len(text))))), 0)
            self.assertEqual(min_palindrome_cuts(text), brute)


if __name__ == "__main__":
    unittest.main()
