import unittest

from rubric import CRITERIA, missing
from teaching_demo import find_by_scanning, find_in_sorted


class TeachingTest(unittest.TestCase):
    def test_sorted_search_is_never_far_from_log2(self):
        rows = list(range(1000))
        self.assertTrue(all(find_in_sorted(rows, wanted) <= 10 for wanted in rows))

    def test_scanning_the_last_row_looks_at_every_row(self):
        self.assertEqual(find_by_scanning([3, 1, 2], 2), 3)

    def test_rubric(self):
        self.assertEqual(missing([True] * len(CRITERIA)), [])
        with self.assertRaises(ValueError):
            missing([True])


unittest.main()
