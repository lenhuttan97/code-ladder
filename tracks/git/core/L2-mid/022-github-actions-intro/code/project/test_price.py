import unittest

from price import total


class PriceTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total(30_000, 2), 60_000)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            total(30_000, -1)


if __name__ == "__main__":
    unittest.main()
