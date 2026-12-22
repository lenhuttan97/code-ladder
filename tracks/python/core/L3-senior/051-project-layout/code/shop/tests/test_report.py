import unittest

from shop_report.report import total_by_product


class ReportTest(unittest.TestCase):
    def test_adds_rows_of_the_same_product(self):
        rows = [
            {"product": "pen", "quantity": "2", "price": "5"},
            {"product": "pen", "quantity": "1", "price": "5"},
        ]
        self.assertEqual(total_by_product(rows), {"pen": 15})

    def test_no_rows(self):
        self.assertEqual(total_by_product([]), {})
