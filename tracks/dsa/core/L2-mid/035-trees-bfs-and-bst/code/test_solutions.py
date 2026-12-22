import random
import unittest

from solutions import (
    TreeNode, build_tree, good_nodes, is_valid_bst, kth_smallest, level_order, lowest_common_ancestor,
    right_side_view,
)


def insert(root, value):
    if root is None:
        return TreeNode(value)
    if value < root.val:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root


def inorder(root):
    return inorder(root.left) + [root.val] + inorder(root.right) if root else []


def preorder(root):
    return [root.val] + preorder(root.left) + preorder(root.right) if root else []


def random_tree(rng, size):
    if size == 0:
        return None
    left = rng.randint(0, size - 1)
    return TreeNode(rng.randint(0, 9), random_tree(rng, left), random_tree(rng, size - 1 - left))


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(9)

    def bst(self):
        values = self.rng.sample(range(50), self.rng.randint(2, 9))
        root = None
        for value in values:
            root = insert(root, value)
        return root, values

    def test_levels(self):
        root = TreeNode(1, TreeNode(2, None, TreeNode(4)), TreeNode(3))
        self.assertEqual(level_order(root), [[1], [2, 3], [4]])
        self.assertEqual(right_side_view(root), [1, 3, 4])
        self.assertEqual(level_order(None), [])

    def test_valid_bst_means_strictly_increasing_inorder(self):
        for _ in range(500):
            root = random_tree(self.rng, self.rng.randint(0, 4))
            values = inorder(root)
            self.assertEqual(is_valid_bst(root), all(a < b for a, b in zip(values, values[1:])))

    def test_bst_queries(self):
        for _ in range(200):
            root, values = self.bst()
            self.assertTrue(is_valid_bst(root))
            for k, value in enumerate(sorted(values), 1):
                self.assertEqual(kth_smallest(root, k), value)
            p, q = self.rng.sample(values, 2)

            def path(target):
                node, seen = root, []
                while True:
                    seen.append(node.val)
                    if node.val == target:
                        return seen
                    node = node.left if target < node.val else node.right

            shared = [a for a, b in zip(path(p), path(q)) if a == b]
            self.assertEqual(lowest_common_ancestor(root, p, q).val, shared[-1])

    def test_good_nodes(self):
        def brute(node, above):
            if node is None:
                return 0
            here = all(value <= node.val for value in above)
            return here + brute(node.left, above + [node.val]) + brute(node.right, above + [node.val])

        for _ in range(200):
            root = random_tree(self.rng, self.rng.randint(0, 8))
            self.assertEqual(good_nodes(root), brute(root, []))

    def test_build_tree(self):
        for _ in range(100):
            root, _ = self.bst()
            rebuilt = build_tree(preorder(root), inorder(root))
            self.assertEqual((preorder(rebuilt), inorder(rebuilt)), (preorder(root), inorder(root)))


if __name__ == "__main__":
    unittest.main()
