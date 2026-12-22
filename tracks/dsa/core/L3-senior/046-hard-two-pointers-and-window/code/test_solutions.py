import random
import unittest
from collections import Counter

from solutions import longest_within_limit, max_sliding_window, min_window, trap, trap_with_arrays


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(46)

    def arrays(self, smallest=0):
        for _ in range(400):
            yield [self.rng.randint(0, 6) for _ in range(self.rng.randint(smallest, 9))]

    def test_trap(self):
        for heights in self.arrays():
            brute = sum(min(max(heights[:i + 1]), max(heights[i:])) - h for i, h in enumerate(heights))
            self.assertEqual(trap(heights), brute)
            self.assertEqual(trap_with_arrays(heights), brute)

    def test_window_maximum(self):
        for nums in self.arrays(smallest=1):
            k = self.rng.randint(1, len(nums))
            self.assertEqual(max_sliding_window(nums, k), [max(nums[i:i + k]) for i in range(len(nums) - k + 1)])

    def test_min_window(self):
        for _ in range(400):
            s = "".join(self.rng.choices("abc", k=self.rng.randint(0, 8)))
            t = "".join(self.rng.choices("abc", k=self.rng.randint(1, 4)))
            windows = [s[i:j] for i in range(len(s)) for j in range(i + 1, len(s) + 1) if Counter(t) <= Counter(s[i:j])]
            result = min_window(s, t)
            self.assertEqual(len(result), min(map(len, windows), default=0))
            self.assertTrue(not result or result in windows)

    def test_longest_within_limit(self):
        for nums in self.arrays():
            limit = self.rng.randint(0, 4)
            spans = [j - i for i in range(len(nums)) for j in range(i + 1, len(nums) + 1)
                     if max(nums[i:j]) - min(nums[i:j]) <= limit]
            self.assertEqual(longest_within_limit(nums, limit), max(spans, default=0))


if __name__ == "__main__":
    unittest.main()
