import unittest

from primes import count_primes, split
from you_do import shared_counter, word_count


class ProcessesTest(unittest.TestCase):
    def test_split_covers_everything_once(self):
        for high, parts in ((100, 7), (10, 10), (20_000, 8)):
            ranges = split(high, parts)
            self.assertEqual([n for low, end in ranges for n in range(low, end)], list(range(high)))

    def test_primes(self):
        self.assertEqual(count_primes((0, 30)), 10)

    def test_word_count(self):
        lines = ["A b", "a c"] * 1500
        self.assertEqual(word_count(lines, chunk=700), {"a": 3000, "b": 1500, "c": 1500})

    def test_shared_counter(self):
        self.assertEqual(shared_counter(), 1000)


if __name__ == "__main__":
    unittest.main()
