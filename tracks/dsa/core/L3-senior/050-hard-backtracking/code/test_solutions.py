import random
import unittest
from itertools import permutations, product

from solutions import can_partition_k, count_queens, solve_n_queens, solve_sudoku

PUZZLE = [
    "53..7....", "6..195...", ".98....6.",
    "8...6...3", "4..8.3..1", "7...2...6",
    ".6....28.", "...419..5", "....8..79",
]


class SolutionsTest(unittest.TestCase):
    def test_queens(self):
        for n in range(1, 8):
            brute = {p for p in permutations(range(n))
                     if len({r - c for r, c in enumerate(p)}) == len({r + c for r, c in enumerate(p)}) == n}
            boards = solve_n_queens(n)
            self.assertEqual({tuple(row.index("Q") for row in board) for board in boards}, brute)
            self.assertEqual(len(boards), len(brute))
            self.assertEqual(count_queens(n), len(brute))
        self.assertEqual(count_queens(8), 92)

    def test_sudoku(self):
        board = [list(row) for row in PUZZLE]
        self.assertTrue(solve_sudoku(board))
        digits = set("123456789")
        for i in range(9):
            self.assertEqual(set(board[i]), digits)
            self.assertEqual({row[i] for row in board}, digits)
            self.assertEqual({board[i // 3 * 3 + r][i % 3 * 3 + c] for r in range(3) for c in range(3)}, digits)
        for before, after in zip(PUZZLE, board):
            self.assertTrue(all(b in (".", a) for b, a in zip(before, after)))

    def test_impossible_sudoku_is_restored(self):
        board = [list("12345678.")] + [list("........9")] + [list("." * 9) for _ in range(7)]
        before = [row[:] for row in board]
        self.assertFalse(solve_sudoku(board))
        self.assertEqual(board, before)

    def test_partition(self):
        rng = random.Random(50)
        for _ in range(300):
            nums = [rng.randint(1, 6) for _ in range(rng.randint(1, 6))]
            k = rng.randint(1, 3)
            brute = any(len({sum(v for v, b in zip(nums, choice) if b == i) for i in range(k)}) == 1
                        for choice in product(range(k), repeat=len(nums)))
            self.assertEqual(can_partition_k(nums, k), brute)


if __name__ == "__main__":
    unittest.main()
