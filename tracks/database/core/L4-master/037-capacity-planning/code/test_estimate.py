import unittest

from estimate import average_per_second, connections_needed, index_bytes, table_bytes
from you_do import days_until_full


class EstimateTest(unittest.TestCase):
    def test_simple_numbers(self):
        self.assertEqual(average_per_second(86_400), 1)
        self.assertEqual(connections_needed(100, 0.1), 10)
        self.assertEqual(table_bytes(100, 10, fill=0.5), 2000)
        self.assertEqual(index_bytes(100, 8, 8, fill=1), 1600)

    def test_disk_that_is_already_too_full(self):
        self.assertLess(days_until_full(100, 90, 1, 1), 0)


unittest.main()
