import random
import unittest
from fractions import Fraction
from itertools import product

from solutions import car_fleet, daily_temperatures, generate_parentheses, next_greater, previous_smaller


def is_balanced(text):
    depth = 0
    for char in text:
        depth += 1 if char == "(" else -1
        if depth < 0:
            return False
    return depth == 0


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(5)

    def arrays(self):
        for _ in range(300):
            yield [self.rng.randint(1, 9) for _ in range(self.rng.randint(0, 9))]

    def test_next_and_previous(self):
        for nums in self.arrays():
            size = range(len(nums))
            later = [next((j for j in range(i + 1, len(nums)) if nums[j] > nums[i]), None) for i in size]
            self.assertEqual(daily_temperatures(nums), [0 if j is None else j - i for i, j in enumerate(later)])
            self.assertEqual(next_greater(nums), [-1 if j is None else nums[j] for j in later])
            smaller = [next((nums[j] for j in range(i - 1, -1, -1) if nums[j] < nums[i]), -1) for i in size]
            self.assertEqual(previous_smaller(nums), smaller)

    def test_car_fleet(self):
        self.assertEqual(car_fleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]), 3)
        self.assertEqual(car_fleet(10, [], []), 0)
        for _ in range(300):
            positions = self.rng.sample(range(10), self.rng.randint(1, 6))
            speeds = [self.rng.randint(1, 4) for _ in positions]
            arrivals = [Fraction(10 - p, s) for p, s in sorted(zip(positions, speeds), reverse=True)]
            real = [max(arrivals[:i + 1]) for i in range(len(arrivals))]
            self.assertEqual(car_fleet(10, positions, speeds), len(set(real)))

    def test_parentheses(self):
        for n in range(1, 6):
            brute = {"".join(p) for p in product("()", repeat=2 * n) if is_balanced(p)}
            result = generate_parentheses(n)
            self.assertEqual(len(result), len(brute))
            self.assertEqual(set(result), brute)


if __name__ == "__main__":
    unittest.main()
