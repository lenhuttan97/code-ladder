import unittest

from ratchet import compare
from shop.money import Money
from shop.orders import total


class ShopTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total([Money(100), Money(50)], "TET"), Money(120))
        self.assertEqual(total([Money(100)], "unknown"), Money(100))

    def test_ratchet(self):
        self.assertEqual(compare({"a": 2}, {"a": 2}), ([], []))
        self.assertEqual(compare({"a": 2}, {"a": 3, "b": 1}), (["a: 2 -> 3", "b: 0 -> 1"], []))


unittest.main()
