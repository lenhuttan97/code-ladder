import random
import unittest
from bisect import bisect_left
from itertools import permutations

from invariant import lower_bound
from meetings import best_by_brute_force, by_end, greedy
from solutions import best_order, insertion_sort, partition, total_wait


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        rng = random.Random(1)
        self.cases = [[rng.randrange(10) for _ in range(rng.randrange(7))] for _ in range(300)]

    def test_lower_bound(self):
        for numbers in map(sorted, self.cases):
            for target in range(-1, 11):
                self.assertEqual(lower_bound(numbers, target), bisect_left(numbers, target))

    def test_earliest_end_is_optimal_on_small_cases(self):
        rng = random.Random(2)
        for _ in range(500):
            meetings = [(s, s + rng.randint(1, 5)) for s in rng.choices(range(10), k=5)]
            self.assertEqual(len(greedy(meetings, by_end)), best_by_brute_force(meetings))

    def test_partition(self):
        for numbers in self.cases:
            work = numbers.copy()
            self.assertEqual(partition(work, 5), sum(n < 5 for n in numbers))
            self.assertEqual(sorted(work), sorted(numbers))

    def test_shortest_job_first(self):
        for durations in self.cases[:60]:
            best = min(map(total_wait, permutations(durations)))
            self.assertEqual(total_wait(best_order(durations)), best)

    def test_insertion_sort(self):
        for numbers in self.cases:
            self.assertEqual(insertion_sort(numbers), sorted(numbers))


unittest.main()
