import random
import unittest

from solutions import INT_MAX, INT_MIN, add, add_would_overflow, reverse_integer, subtract

EDGES = [0, 1, -1, 2, -2, INT_MAX, INT_MAX - 1, INT_MIN, INT_MIN + 1]


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        rng = random.Random(19)
        self.values = EDGES + [rng.randint(INT_MIN, INT_MAX) for _ in range(60)]

    @staticmethod
    def wrap(value):
        return (value - INT_MIN) % 2**32 + INT_MIN

    def test_add_and_subtract(self):
        for a in self.values:
            for b in self.values:
                self.assertEqual(add(a, b), self.wrap(a + b))
                self.assertEqual(subtract(a, b), self.wrap(a - b))
                self.assertEqual(add_would_overflow(a, b), not INT_MIN <= a + b <= INT_MAX)

    def test_reverse_integer(self):
        for x in self.values + [120, -120, 1534236469, 1463847412, 2147483641]:
            expected = int(str(abs(x))[::-1]) * (-1 if x < 0 else 1)
            self.assertEqual(reverse_integer(x), expected if INT_MIN <= expected <= INT_MAX else 0)


if __name__ == "__main__":
    unittest.main()
