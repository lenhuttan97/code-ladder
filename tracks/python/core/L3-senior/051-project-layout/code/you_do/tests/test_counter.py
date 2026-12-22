import unittest

from word_count.counter import count_words


class CounterTest(unittest.TestCase):
    def test_spaces_and_newlines(self):
        self.assertEqual(count_words("  one two\nthree "), 3)
