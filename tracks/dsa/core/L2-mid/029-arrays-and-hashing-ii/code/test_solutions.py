import math
import random
import unittest

from solutions import (
    decode, encode, group_anagrams, is_valid_sudoku, longest_consecutive, product_except_self, top_k_frequent,
)


class SolutionsTest(unittest.TestCase):
    def test_group_anagrams(self):
        groups = group_anagrams(["lan", "nal", "mai", "ami", "ha", ""])
        self.assertEqual(groups, [["lan", "nal"], ["mai", "ami"], ["ha"], [""]])

    def test_top_k_frequent(self):
        self.assertEqual(top_k_frequent([5, 5, 5, 2, 2, 9], 2), [5, 2])
        self.assertEqual(top_k_frequent([7], 1), [7])

    def test_product_matches_brute_force(self):
        rng = random.Random(1)
        for _ in range(200):
            nums = [rng.randint(-4, 4) for _ in range(rng.randint(2, 7))]
            brute = [math.prod(nums[:i] + nums[i + 1:]) for i in range(len(nums))]
            self.assertEqual(product_except_self(nums), brute)

    def test_sudoku(self):
        board = [["."] * 9 for _ in range(9)]
        board[0][0] = board[1][3] = board[3][1] = "5"
        self.assertTrue(is_valid_sudoku(board))
        for row, col in ((0, 8), (8, 0), (2, 2)):
            bad = [line[:] for line in board]
            bad[row][col] = "5"
            self.assertFalse(is_valid_sudoku(bad))

    def test_encode_round_trip(self):
        for words in ([], [""], ["a#b", "12#", "", "xin chào"], ["#", "3#abc"]):
            self.assertEqual(decode(encode(words)), words)

    def test_longest_consecutive_matches_brute_force(self):
        rng = random.Random(2)
        for _ in range(200):
            nums = [rng.randint(-6, 6) for _ in range(rng.randint(0, 10))]
            brute = max((size for size in range(14) for low in nums
                         if all(low + step in nums for step in range(size))), default=0)
            self.assertEqual(longest_consecutive(nums), brute)


if __name__ == "__main__":
    unittest.main()
