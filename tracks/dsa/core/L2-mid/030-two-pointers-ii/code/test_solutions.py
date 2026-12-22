import random
import unittest
from itertools import combinations

from solutions import count_pairs_below, max_area, three_sum, three_sum_closest


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(3)

    def arrays(self, low, high, min_size):
        for _ in range(300):
            yield [self.rng.randint(low, high) for _ in range(self.rng.randint(min_size, 9))]

    def test_three_sum(self):
        for nums in self.arrays(-4, 4, 0):
            brute = {tuple(sorted(c)) for c in combinations(nums, 3) if sum(c) == 0}
            result = three_sum(nums)
            self.assertEqual(sorted(map(tuple, result)), sorted(brute))

    def test_max_area(self):
        for heights in self.arrays(0, 9, 2):
            brute = max((j - i) * min(heights[i], heights[j]) for i, j in combinations(range(len(heights)), 2))
            self.assertEqual(max_area(heights), brute)

    def test_three_sum_closest(self):
        for nums in self.arrays(-9, 9, 3):
            brute = min(abs(sum(c) - 5) for c in combinations(nums, 3))
            self.assertEqual(abs(three_sum_closest(nums, 5) - 5), brute)

    def test_count_pairs_below(self):
        for nums in self.arrays(-5, 5, 0):
            self.assertEqual(count_pairs_below(nums, 2), sum(a + b < 2 for a, b in combinations(nums, 2)))


if __name__ == "__main__":
    unittest.main()
