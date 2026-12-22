import unittest

from merge3 import merge_files


class MergeTest(unittest.TestCase):
    def test_delete_against_change_is_a_conflict(self):
        self.assertEqual(merge_files({"a": "1"}, {}, {"a": "2"}), ({}, ["a"]))

    def test_same_change_on_both_sides_is_not(self):
        self.assertEqual(merge_files({"a": "1"}, {"a": "2"}, {"a": "2"}), ({"a": "2"}, []))

    def test_swapping_sides_gives_the_same_result(self):
        base, ours, theirs = {"a": "1", "b": "1"}, {"a": "2", "b": "1"}, {"a": "1"}
        self.assertEqual(merge_files(base, ours, theirs), merge_files(base, theirs, ours))


unittest.main()
