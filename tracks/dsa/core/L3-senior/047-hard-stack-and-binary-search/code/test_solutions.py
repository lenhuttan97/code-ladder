import random
import statistics
import unittest
from itertools import combinations

from solutions import count_visible, find_median, largest_rectangle, maximal_rectangle, min_largest_sum


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(47)

    def array(self, smallest=0, largest=8):
        return [self.rng.randint(0, 6) for _ in range(self.rng.randint(smallest, largest))]

    def test_largest_rectangle(self):
        for _ in range(400):
            h = self.array()
            brute = max((min(h[i:j]) * (j - i) for i in range(len(h)) for j in range(i + 1, len(h) + 1)), default=0)
            self.assertEqual(largest_rectangle(h), brute)

    def test_median(self):
        for _ in range(600):
            a, b = sorted(self.array()), sorted(self.array())
            if a or b:
                self.assertEqual(find_median(a, b), statistics.median(a + b))
        with self.assertRaises(ValueError):
            find_median([], [])

    def test_maximal_rectangle(self):
        self.assertEqual(maximal_rectangle([]), 0)
        for _ in range(200):
            rows, columns = self.rng.randint(1, 4), self.rng.randint(1, 4)
            grid = ["".join(self.rng.choices("01", k=columns)) for _ in range(rows)]
            brute = max(
                ((bottom - top) * (right - left)
                 for top in range(rows) for bottom in range(top + 1, rows + 1)
                 for left in range(columns) for right in range(left + 1, columns + 1)
                 if all("0" not in row[left:right] for row in grid[top:bottom])),
                default=0)
            self.assertEqual(maximal_rectangle(grid), brute)

    def test_min_largest_sum(self):
        for _ in range(300):
            nums = self.array(smallest=1)
            parts = self.rng.randint(1, len(nums))
            brute = min(
                max(sum(nums[i:j]) for i, j in zip((0, *cuts), (*cuts, len(nums))))
                for cuts in combinations(range(1, len(nums)), parts - 1))
            self.assertEqual(min_largest_sum(nums, parts), brute)

    def test_count_visible(self):
        for _ in range(300):
            h = self.rng.sample(range(20), self.rng.randint(0, 8))
            brute = [sum(max(h[i + 1:j], default=-1) < min(h[i], h[j]) for j in range(i + 1, len(h)))
                     for i in range(len(h))]
            self.assertEqual(count_visible(h), brute)


if __name__ == "__main__":
    unittest.main()
