import math
import random
import unittest
from functools import lru_cache
from itertools import combinations

from solutions import (
    can_partition, coin_change, count_palindromes, length_of_lis, longest_palindrome, max_product, num_decodings,
    rob, rob_circle, word_break,
)


def subsets(items):
    return [c for size in range(len(items) + 1) for c in combinations(items, size)]


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(15)

    def arrays(self, low, high, max_size=8):
        for _ in range(200):
            yield [self.rng.randint(low, high) for _ in range(self.rng.randint(1, max_size))]

    def test_rob(self):
        for money in self.arrays(0, 9):
            n = len(money)
            ok = [c for c in subsets(range(n)) if all(b - a > 1 for a, b in zip(c, c[1:]))]
            self.assertEqual(rob(money), max(sum(money[i] for i in c) for c in ok))
            ring = [c for c in ok if n == 1 or not (0 in c and n - 1 in c)]
            self.assertEqual(rob_circle(money), max(sum(money[i] for i in c) for c in ring))

    def test_coin_change(self):
        for coins in self.arrays(1, 7, 3):
            amount = self.rng.randint(0, 12)

            @lru_cache(None)
            def brute(left):
                return 0 if left == 0 else min((1 + brute(left - c) for c in coins if c <= left), default=math.inf)

            self.assertEqual(coin_change(coins, amount), -1 if brute(amount) == math.inf else brute(amount))

    def test_word_break(self):
        def brute(s, words):
            return s == "" or any(brute(s[len(w):], words) for w in words if s.startswith(w))

        for _ in range(200):
            text = lambda size: "".join(self.rng.choice("ab") for _ in range(size))
            s, words = text(self.rng.randint(0, 7)), [text(self.rng.randint(1, 3)) for _ in range(2)]
            self.assertEqual(word_break(s, words), brute(s, words))

    def test_num_decodings(self):
        def brute(s):
            if not s:
                return 1
            return sum(brute(s[k:]) for k in (1, 2) if len(s) >= k and s[0] != "0" and int(s[:k]) <= 26)

        for _ in range(300):
            s = "".join(self.rng.choice("01267") for _ in range(self.rng.randint(1, 7)))
            self.assertEqual(num_decodings(s), brute(s))

    def test_sequences(self):
        for nums in self.arrays(-4, 4):
            increasing = max(len(c) for c in subsets(nums) if all(a < b for a, b in zip(c, c[1:])))
            self.assertEqual(length_of_lis(nums), increasing)
            runs = [nums[i:j] for i in range(len(nums)) for j in range(i + 1, len(nums) + 1)]
            self.assertEqual(max_product(nums), max(map(math.prod, runs)))

    def test_partition(self):
        for nums in self.arrays(1, 9):
            self.assertEqual(can_partition(nums), any(2 * sum(c) == sum(nums) for c in subsets(nums)))

    def test_palindromes(self):
        for _ in range(200):
            s = "".join(self.rng.choice("ab") for _ in range(self.rng.randint(1, 8)))
            pieces = [s[i:j] for i in range(len(s)) for j in range(i + 1, len(s) + 1)]
            found = [p for p in pieces if p == p[::-1]]
            self.assertEqual(count_palindromes(s), len(found))
            longest = longest_palindrome(s)
            self.assertIn(longest, found)
            self.assertEqual(len(longest), max(map(len, found)))


if __name__ == "__main__":
    unittest.main()
