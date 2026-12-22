import random
import unittest
from itertools import product

from solutions import coin_change, k_closest, oranges_rotting, partition_labels, ship_within_days, subarray_sum


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(1)

    def test_subarray_sum(self):
        for _ in range(300):
            numbers = [self.rng.randint(-3, 3) for _ in range(self.rng.randint(1, 8))]
            size = len(numbers)
            brute = sum(sum(numbers[i:j]) == 2 for i in range(size) for j in range(i + 1, size + 1))
            self.assertEqual(subarray_sum(numbers, 2), brute)

    def test_ship_within_days(self):
        self.assertEqual(ship_within_days(list(range(1, 11)), 5), 15)
        self.assertEqual(ship_within_days([3, 2, 2, 4, 1, 4], 3), 6)

    def test_oranges(self):
        self.assertEqual(oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]), 4)
        self.assertEqual(oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]), -1)
        self.assertEqual(oranges_rotting([[0, 2]]), 0)

    def test_k_closest(self):
        for _ in range(100):
            points = [[self.rng.randint(-9, 9), self.rng.randint(-9, 9)] for _ in range(8)]
            distance = lambda p: p[0] ** 2 + p[1] ** 2
            self.assertEqual(sorted(map(distance, k_closest(points, 3))), sorted(map(distance, points))[:3])

    def test_partition_labels(self):
        self.assertEqual(partition_labels("ababcbacadefegdehijhklij"), [9, 7, 8])

    def test_coin_change(self):
        for _ in range(100):
            coins, amount = self.rng.sample(range(1, 8), 2), self.rng.randint(0, 12)
            counts = [sum(use) for use in product(range(13), repeat=2)
                      if use[0] * coins[0] + use[1] * coins[1] == amount]
            self.assertEqual(coin_change(coins, amount), min(counts, default=-1))


unittest.main()
