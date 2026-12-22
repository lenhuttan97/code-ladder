import random
import unittest

from solutions import count_active, employee_free_time, min_interval, skyline


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(54)

    def interval(self, largest=12):
        start = self.rng.randint(0, largest - 1)
        return [start, self.rng.randint(start + 1, largest)]

    def test_queries(self):
        for _ in range(400):
            intervals = [self.interval() for _ in range(self.rng.randint(0, 6))]
            queries = self.rng.choices(range(14), k=6)
            covering = [[e - s + 1 for s, e in intervals if s <= q <= e] for q in queries]
            self.assertEqual(min_interval(intervals, queries), [min(sizes, default=-1) for sizes in covering])
            self.assertEqual(count_active(intervals, queries), [len(sizes) for sizes in covering])

    def test_free_time(self):
        for _ in range(300):
            schedules = [[self.interval()] for _ in range(self.rng.randint(1, 5))]
            shifts = [schedule[0] for schedule in schedules]
            busy = {x for s, e in shifts for x in range(s, e)}
            expected = [x for x in range(min(busy), max(busy)) if x not in busy]
            result = employee_free_time(schedules)
            self.assertEqual([x for s, e in result for x in range(s, e)], expected)
            self.assertTrue(all(a[1] < b[0] for a, b in zip(result, result[1:])))

    def test_skyline(self):
        for _ in range(300):
            buildings = [[*self.interval(), self.rng.randint(1, 5)] for _ in range(self.rng.randint(0, 5))]
            heights = [max((h for left, right, h in buildings if left <= x < right), default=0) for x in range(13)]
            expected = [[x, h] for x, h in enumerate(heights) if h != (heights[x - 1] if x else 0)]
            self.assertEqual(skyline(buildings), expected)


if __name__ == "__main__":
    unittest.main()
