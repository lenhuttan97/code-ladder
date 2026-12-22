import random
import unittest
from collections import deque

from potential import bank_balance
from solutions import TwoStackQueue, binary_counter_flips, next_greater
from union_find import UnionFind


class SolutionsTest(unittest.TestCase):
    def test_bank_never_goes_negative(self):
        self.assertEqual(bank_balance(100_000), 0)

    def test_queue_matches_deque(self):
        rng, queue, expected, pushes = random.Random(1), TwoStackQueue(), deque(), 0
        for step in range(5000):
            if expected and rng.random() < 0.5:
                self.assertEqual(queue.pop(), expected.popleft())
            else:
                queue.push(step)
                expected.append(step)
                pushes += 1
        self.assertLessEqual(queue.moves, pushes)

    def test_next_greater_matches_brute_force(self):
        rng = random.Random(2)
        for _ in range(200):
            numbers = [rng.randrange(20) for _ in range(rng.randrange(12))]
            brute = [next((x for x in numbers[i + 1:] if x > n), -1) for i, n in enumerate(numbers)]
            self.assertEqual(next_greater(numbers)[0], brute)

    def test_counter_flips_stay_below_two_per_increment(self):
        for count in (1, 7, 1000, 4096):
            self.assertLess(binary_counter_flips(count), 2 * count)

    def test_union_find_variants_agree(self):
        rng = random.Random(3)
        groups = [UnionFind(50, s, c) for s in (True, False) for c in (True, False)]
        for _ in range(40):
            a, b = rng.randrange(50), rng.randrange(50)
            for group in groups:
                group.union(a, b)
        for a in range(50):
            self.assertEqual(len({g.find(a) == g.find(0) for g in groups}), 1)


unittest.main()
