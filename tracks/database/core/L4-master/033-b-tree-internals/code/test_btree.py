import random
import unittest

from btree import BTree


class BTreeTest(unittest.TestCase):
    def test_matches_a_sorted_list(self):
        for seed in range(20):
            keys = random.Random(seed).sample(range(1000), 300)
            tree = BTree(capacity=4)
            for key in keys:
                tree.insert(key)
            expected = sorted(keys)
            self.assertEqual([k for leaf in list(tree.levels())[-1] for k in leaf], expected)
            self.assertEqual(tree.between(200, 700)[0], [k for k in expected if 200 <= k <= 700])
            for key in (0, 500, 999):
                self.assertEqual(tree.contains(key)[0], key in keys)

    def test_every_leaf_is_reached_with_the_same_number_of_pages(self):
        tree = BTree(capacity=3)
        for key in range(200):
            tree.insert(key)
        self.assertEqual(len({tree.contains(key)[1] for key in range(200)}), 1)


unittest.main()
