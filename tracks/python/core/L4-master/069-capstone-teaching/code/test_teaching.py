import unittest

from reading_time import minutes, too_many_terms


class TeachingTest(unittest.TestCase):
    def test_minutes(self):
        self.assertEqual(minutes("a " * 400), 2)

    def test_terms(self):
        self.assertEqual(too_many_terms("frame bytecode", ["frame", "bytecode"]), [])


unittest.main()
