import random
import unittest
from itertools import combinations

from solutions import can_attend_all, erase_overlap, insert, merge, min_meeting_rooms


def overlap(a, b):
    return a[0] < b[1] and b[0] < a[1]


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(17)

    def interval(self):
        start = self.rng.randint(0, 9)
        return [start, start + self.rng.randint(1, 4)]

    def samples(self):
        for _ in range(400):
            yield [self.interval() for _ in range(self.rng.randint(0, 6))]

    def covered(self, intervals):
        """Half-integer steps, so [1, 2] and [3, 4] stay apart while [1, 2] and [2, 3] join."""
        return {x for a, b in intervals for x in range(2 * a, 2 * b + 1)}

    def assert_disjoint_sorted(self, intervals):
        self.assertTrue(all(a[1] < b[0] for a, b in zip(intervals, intervals[1:])))

    def test_merge_and_insert(self):
        for intervals in self.samples():
            before = [i[:] for i in intervals]
            merged = merge(intervals)
            self.assertEqual(intervals, before)
            self.assert_disjoint_sorted(merged)
            self.assertEqual(self.covered(merged), self.covered(intervals))
            self.assertEqual(insert(merged, new := self.interval()), merge([*merged, new]))

    def test_erase_overlap(self):
        for intervals in self.samples():
            keep = max(size for size in range(len(intervals) + 1) for chosen in combinations(intervals, size)
                       if not any(overlap(a, b) for a, b in combinations(chosen, 2)))
            self.assertEqual(erase_overlap(intervals), len(intervals) - keep)

    def test_meetings(self):
        for meetings in self.samples():
            self.assertEqual(can_attend_all(meetings), not any(overlap(a, b) for a, b in combinations(meetings, 2)))
            busiest = max((sum(a <= time < b for a, b in meetings) for time in range(14)), default=0)
            self.assertEqual(min_meeting_rooms(meetings), busiest)


if __name__ == "__main__":
    unittest.main()
