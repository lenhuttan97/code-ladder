import random
import unittest
from itertools import combinations, permutations

from solutions import can_finish, count_components, find_order, find_redundant_connection, valid_tree


def components(n, edges):
    groups = [{i} for i in range(n)]
    for a, b in edges:
        left = next(g for g in groups if a in g)
        right = next(g for g in groups if b in g)
        if left is not right:
            groups.remove(right)
            left |= right
    return len(groups)


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(14)

    def test_order(self):
        for _ in range(200):
            n = self.rng.randint(1, 5)
            pairs = [[a, b] for a in range(n) for b in range(n) if a != b and self.rng.random() < 0.25]
            respects = lambda order: all(order.index(b) < order.index(a) for a, b in pairs)
            possible = any(respects(order) for order in permutations(range(n)))
            order = find_order(n, pairs)
            self.assertEqual(can_finish(n, pairs), possible)
            self.assertEqual(bool(order), possible)
            if possible:
                self.assertEqual(sorted(order), list(range(n)))
                self.assertTrue(respects(order))

    def test_components_and_tree(self):
        for _ in range(300):
            n = self.rng.randint(1, 6)
            edges = [[a, b] for a, b in combinations(range(n), 2) if self.rng.random() < 0.35]
            self.assertEqual(count_components(n, edges), components(n, edges))
            connected = components(n, edges) == 1
            has_cycle = any(components(n, edges) == components(n, edges[:i] + edges[i + 1:]) for i in range(len(edges)))
            self.assertEqual(valid_tree(n, edges), connected and not has_cycle)

    def test_redundant_connection(self):
        for _ in range(200):
            n = self.rng.randint(3, 7)
            tree = [[self.rng.randint(1, node - 1), node] for node in range(2, n + 1)]
            extra = self.rng.choice([[a, b] for a, b in combinations(range(1, n + 1), 2) if [a, b] not in tree])
            edges = tree + [extra]
            self.rng.shuffle(edges)
            zero_based = [[a - 1, b - 1] for a, b in edges]
            brute = [edges[i] for i in range(n) if components(n, zero_based[:i] + zero_based[i + 1:]) == 1][-1]
            self.assertEqual(find_redundant_connection(edges), brute)


if __name__ == "__main__":
    unittest.main()
