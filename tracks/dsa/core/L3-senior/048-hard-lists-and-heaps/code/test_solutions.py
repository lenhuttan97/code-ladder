import random
import statistics
import unittest

from solutions import (MedianFinder, from_values, merge_k_by_pairs, merge_k_lists, reverse_k_group, smallest_range,
                       to_values)


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(48)

    def sorted_lists(self, smallest):
        return [sorted(self.rng.choices(range(12), k=self.rng.randint(smallest, 5)))
                for _ in range(self.rng.randint(smallest, 5))]

    def test_merge(self):
        for _ in range(300):
            lists = self.sorted_lists(0)
            for merge in (merge_k_lists, merge_k_by_pairs):
                self.assertEqual(to_values(merge([from_values(v) for v in lists])), sorted(sum(lists, [])))

    def test_median(self):
        for _ in range(100):
            finder, seen = MedianFinder(), []
            for _ in range(20):
                seen.append(self.rng.randint(-9, 9))
                finder.add(seen[-1])
                self.assertEqual(finder.median(), statistics.median(seen))

    def test_reverse_groups(self):
        for size in range(9):
            for k in range(1, 6):
                values = list(range(size))
                full = size - size % k
                expected = [v for i in range(0, full, k) for v in reversed(values[i:i + k])] + values[full:]
                self.assertEqual(to_values(reverse_k_group(from_values(values), k)), expected)

    def test_smallest_range(self):
        for _ in range(300):
            lists = self.sorted_lists(1)
            points = sorted(set(sum(lists, [])))
            brute = min((b - a, a) for a in points for b in points
                        if a <= b and all(any(a <= v <= b for v in values) for values in lists))
            low, high = smallest_range(lists)
            self.assertEqual((high - low, low), brute)


if __name__ == "__main__":
    unittest.main()
