import unittest

from slow_report import build_report
from you_do import fast_report


class ReportTest(unittest.TestCase):
    def test_versions_agree(self):
        orders = [{"id": 1, "customer": 5, "total": 10}, {"id": 2, "customer": 5, "total": 7},
                  {"id": 3, "customer": 1, "total": 1}]
        self.assertEqual(build_report(orders), {5: 17, 1: 1})
        self.assertEqual(fast_report(orders), build_report(orders))
        self.assertEqual(fast_report([]), {})


unittest.main()
