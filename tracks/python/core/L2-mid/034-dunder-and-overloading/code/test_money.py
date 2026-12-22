import unittest

from money import Money
from you_do import Cart, Multiplier, Temperature


class MoneyTest(unittest.TestCase):
    def test_operations_do_not_change_operands(self):
        a = Money(10)
        self.assertEqual((a + Money(5), a * 3, a), (Money(15), Money(30), Money(10)))

    def test_comparison(self):
        self.assertTrue(Money(1) <= Money(1) < Money(2))
        self.assertNotEqual(Money(1), 1)
        self.assertNotEqual(Money(1, "USD"), Money(1, "VND"))
        self.assertEqual(hash(Money(1)), hash(Money(1)))

    def test_rejects_mixed_types(self):
        for action in (lambda: Money(1) + 1, lambda: 1 + Money(1), lambda: Money(1) < 1, lambda: Money(1) * 1.5):
            with self.assertRaises(TypeError):
                action()


class YouDoTest(unittest.TestCase):
    def test_temperature_sorts(self):
        self.assertEqual(sorted([Temperature(30), Temperature(-2)]), [Temperature(-2), Temperature(30)])

    def test_cart(self):
        cart = Cart()
        self.assertFalse(cart)
        cart["tea"] = 2
        self.assertEqual((cart["tea"], cart["cake"], list(cart), len(cart)), (2, 0, ["tea"], 1))
        with self.assertRaises(ValueError):
            cart["tea"] = 0
        del cart["tea"]
        self.assertEqual(len(cart), 0)

    def test_multiplier(self):
        self.assertEqual(list(map(Multiplier(3), [1, 2])), [3, 6])


if __name__ == "__main__":
    unittest.main()
