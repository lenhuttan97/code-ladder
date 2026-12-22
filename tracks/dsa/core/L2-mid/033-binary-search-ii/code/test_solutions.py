import math
import random
import unittest
from itertools import combinations

from solutions import TimeMap, find_min_rotated, min_eating_speed, search_rotated, ship_capacity


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(6)

    def test_min_eating_speed(self):
        for _ in range(300):
            piles = [self.rng.randint(1, 12) for _ in range(self.rng.randint(1, 5))]
            hours = len(piles) + self.rng.randint(0, 6)
            brute = next(s for s in range(1, 13) if sum(math.ceil(p / s) for p in piles) <= hours)
            self.assertEqual(min_eating_speed(piles, hours), brute)

    def test_rotated(self):
        for size in range(1, 8):
            values = sorted(self.rng.sample(range(20), size))
            for shift in range(size):
                nums = values[shift:] + values[:shift]
                self.assertEqual(find_min_rotated(nums), values[0])
                for target in range(-1, 21):
                    self.assertEqual(search_rotated(nums, target), nums.index(target) if target in nums else -1)

    def test_time_map(self):
        store = TimeMap()
        store.set("city", "Huế", 5)
        store.set("city", "Đà Nẵng", 9)
        self.assertEqual([store.get("city", t) for t in (4, 5, 8, 9, 100)], ["", "Huế", "Huế", "Đà Nẵng", "Đà Nẵng"])
        self.assertEqual(store.get("missing", 5), "")

    def test_ship_capacity(self):
        for _ in range(200):
            weights = [self.rng.randint(1, 9) for _ in range(self.rng.randint(1, 6))]
            days = self.rng.randint(1, len(weights))
            brute = min(
                max(sum(weights[a:b]) for a, b in zip((0, *cuts), (*cuts, len(weights))))
                for count in range(days) for cuts in combinations(range(1, len(weights)), count)
            )
            self.assertEqual(ship_capacity(weights, days), brute)


if __name__ == "__main__":
    unittest.main()
