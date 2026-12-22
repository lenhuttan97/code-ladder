import itertools
import random
import unittest

from solutions import (
    KEYPAD, combination_sum, combination_sum_once, letter_combinations, palindrome_partitions, permutations,
    subsets, subsets_with_duplicates, word_exists,
)


def powerset(nums):
    return [c for size in range(len(nums) + 1) for c in itertools.combinations(nums, size)]


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(12)

    def same(self, result, expected):
        self.assertEqual(sorted(map(tuple, result)), sorted(map(tuple, expected)))

    def test_subsets_and_permutations(self):
        for size in range(6):
            nums = list(range(size))
            self.same(subsets(nums), powerset(nums))
            self.same(permutations(nums), itertools.permutations(nums))

    def test_duplicates(self):
        for _ in range(200):
            nums = [self.rng.randint(1, 4) for _ in range(self.rng.randint(1, 6))]
            unique = set(powerset(sorted(nums)))
            self.same(subsets_with_duplicates(nums), unique)
            self.same(combination_sum_once(nums, 6), [c for c in unique if sum(c) == 6])

    def test_combination_sum(self):
        for _ in range(100):
            nums, target = self.rng.sample(range(2, 9), 3), self.rng.randint(1, 10)
            brute = [c for size in range(1, 6)
                     for c in itertools.combinations_with_replacement(sorted(nums), size) if sum(c) == target]
            self.same(combination_sum(nums, target), brute)

    def test_word_exists(self):
        board = [list("CAT"), list("OXO"), list("DEN")]
        before = [row[:] for row in board]
        self.assertTrue(word_exists(board, "CATON"))
        self.assertTrue(word_exists(board, "DOC"))
        self.assertFalse(word_exists(board, "CAC"))
        self.assertFalse(word_exists(board, "CX"))
        self.assertEqual(board, before)

    def test_palindrome_partitions(self):
        for _ in range(100):
            s = "".join(self.rng.choice("ab") for _ in range(self.rng.randint(1, 7)))
            brute = []
            for cuts in powerset(range(1, len(s))):
                pieces = [s[a:b] for a, b in zip((0, *cuts), (*cuts, len(s)))]
                if all(p == p[::-1] for p in pieces):
                    brute.append(pieces)
            self.same(palindrome_partitions(s), brute)

    def test_letter_combinations(self):
        self.assertEqual(letter_combinations(""), [])
        self.assertEqual(letter_combinations("27"), ["".join(p) for p in itertools.product(KEYPAD["2"], KEYPAD["7"])])


if __name__ == "__main__":
    unittest.main()
