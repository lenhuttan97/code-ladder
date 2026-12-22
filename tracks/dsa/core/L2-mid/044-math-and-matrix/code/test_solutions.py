import random
import unittest
from itertools import product

from solutions import DetectSquares, multiply, power, rotate, set_zeroes, spiral_order


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(18)

    def matrix(self, rows, cols, low=0, high=5):
        return [[self.rng.randint(low, high) for _ in range(cols)] for _ in range(rows)]

    def test_rotate(self):
        for n in range(1, 6):
            matrix = self.matrix(n, n)
            expected = [list(row) for row in zip(*matrix[::-1])]
            rotate(matrix)
            self.assertEqual(matrix, expected)

    def test_spiral(self):
        def brute(matrix):
            return list(matrix[0]) + brute(list(zip(*matrix[1:]))[::-1]) if matrix else []

        for rows, cols in product(range(1, 6), repeat=2):
            matrix = [[row * cols + col for col in range(cols)] for row in range(rows)]
            self.assertEqual(spiral_order(matrix), brute(matrix))

    def test_power(self):
        for base, exponent in product((-2, 0.5, 3), range(-9, 10)):
            self.assertAlmostEqual(power(base, exponent), base**exponent)

    def test_set_zeroes(self):
        for _ in range(300):
            matrix = self.matrix(self.rng.randint(1, 4), self.rng.randint(1, 4))
            zero_rows = {r for r, row in enumerate(matrix) if 0 in row}
            zero_cols = {c for c, col in enumerate(zip(*matrix)) if 0 in col}
            expected = [[0 if r in zero_rows or c in zero_cols else value for c, value in enumerate(row)]
                        for r, row in enumerate(matrix)]
            set_zeroes(matrix)
            self.assertEqual(matrix, expected)

    def test_multiply(self):
        for _ in range(300):
            a, b = self.rng.randint(0, 10**6), self.rng.randint(0, 10**4)
            self.assertEqual(multiply(str(a), str(b)), str(a * b))

    def test_detect_squares(self):
        for _ in range(50):
            squares, points = DetectSquares(), []
            for _ in range(12):
                point = [self.rng.randint(0, 3), self.rng.randint(0, 3)]
                squares.add(point)
                points.append(point)
            x, y = self.rng.randint(0, 3), self.rng.randint(0, 3)
            brute = sum(
                a[0] == x and c[1] == y and a[1] == b[1] and b[0] == c[0]
                and b[0] != x and abs(b[0] - x) == abs(b[1] - y)
                for a, b, c in product(points, repeat=3)
            )
            self.assertEqual(squares.count([x, y]), brute)


if __name__ == "__main__":
    unittest.main()
