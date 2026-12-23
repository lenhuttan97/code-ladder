import unittest

from pricing import line_total


class LineTotalTest(unittest.TestCase):
    def test_no_discount_below_ten(self):
        self.assertEqual(line_total(10_000, 9), 90_000)

    def test_discount_above_ten(self):
        self.assertEqual(line_total(10_000, 20), 180_000)

    def test_discount_at_ten(self):
        self.assertEqual(line_total(10_000, 10), 90_000)


if __name__ == "__main__":
    unittest.main()
