import random
import unittest

from solutions import TreeNode, deserialize, diameter, find_words, max_path, max_path_sum, serialize


def random_tree(rng, size):
    if size == 0:
        return None
    left = rng.randint(0, size - 1)
    return TreeNode(rng.randint(-9, 9), random_tree(rng, left), random_tree(rng, size - 1 - left))


def all_paths(root):
    """Every simple path of the tree, found by walking it as a graph."""
    neighbours = {}

    def link(node):
        neighbours.setdefault(node, [])
        for child in (node.left, node.right):
            if child:
                neighbours[node].append(child)
                neighbours.setdefault(child, []).append(node)
                link(child)

    def walk(path):
        yield path
        for following in neighbours[path[-1]]:
            if following not in path:
                yield from walk(path + [following])

    link(root)
    for start in neighbours:
        yield from walk([start])


def can_spell(board, word):
    def walk(row, column, i, used):
        if not (0 <= row < len(board) and 0 <= column < len(board[0])) or (row, column) in used:
            return False
        if board[row][column] != word[i]:
            return False
        used = used | {(row, column)}
        steps = ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1))
        return i == len(word) - 1 or any(walk(r, c, i + 1, used) for r, c in steps)

    return any(walk(r, c, 0, frozenset()) for r in range(len(board)) for c in range(len(board[0])))


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(49)

    def test_paths(self):
        for _ in range(300):
            root = random_tree(self.rng, self.rng.randint(1, 7))
            paths = list(all_paths(root))
            best = max(sum(n.value for n in p) for p in paths)
            self.assertEqual(max_path_sum(root), best)
            self.assertEqual(sum(max_path(root)), best)
            self.assertIn(max_path(root), [[n.value for n in p] for p in paths])
            self.assertEqual(diameter(root), max(map(len, paths)) - 1)

    def test_serialize(self):
        self.assertEqual(serialize(TreeNode(1, TreeNode(2), TreeNode(-3))), "1,2,#,#,-3,#,#")
        for size in range(12):
            text = serialize(random_tree(self.rng, size))
            self.assertEqual(serialize(deserialize(text)), text)

    def test_find_words(self):
        for _ in range(200):
            board = ["".join(self.rng.choices("abc", k=3)) for _ in range(3)]
            words = list({"".join(self.rng.choices("abc", k=self.rng.randint(1, 5))) for _ in range(8)})
            self.assertEqual(sorted(find_words(board, words)), sorted(w for w in words if can_spell(board, w)))


if __name__ == "__main__":
    unittest.main()
