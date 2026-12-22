import random
import unittest
from collections import Counter

from solutions import character_replacement, check_inclusion, longest_with_k_distinct, min_window_sum


def windows(items):
    return [items[i:j] for i in range(len(items)) for j in range(i + 1, len(items) + 1)]


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(4)

    def text(self, low=0, high=10):
        return "".join(self.rng.choice("abc") for _ in range(self.rng.randint(low, high)))

    def test_character_replacement(self):
        for _ in range(300):
            s, k = self.text(), self.rng.randint(0, 3)
            brute = max((len(w) for w in windows(s) if len(w) - max(Counter(w).values()) <= k), default=0)
            self.assertEqual(character_replacement(s, k), brute)

    def test_check_inclusion(self):
        for _ in range(300):
            pattern, text = self.text(1, 4), self.text()
            brute = any(sorted(w) == sorted(pattern) for w in windows(text))
            self.assertEqual(check_inclusion(pattern, text), brute)

    def test_longest_with_k_distinct(self):
        for _ in range(300):
            s, k = self.text(), self.rng.randint(1, 3)
            brute = max((len(w) for w in windows(s) if len(set(w)) <= k), default=0)
            self.assertEqual(longest_with_k_distinct(s, k), brute)

    def test_min_window_sum(self):
        for _ in range(300):
            nums = [self.rng.randint(1, 6) for _ in range(self.rng.randint(0, 9))]
            brute = min((len(w) for w in windows(nums) if sum(w) >= 11), default=0)
            self.assertEqual(min_window_sum(nums, 11), brute)


if __name__ == "__main__":
    unittest.main()
