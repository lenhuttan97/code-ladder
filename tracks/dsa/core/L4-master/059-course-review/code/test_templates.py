import random
import unittest
from bisect import bisect_left
from collections import Counter

from capstone import top_words
from review_plan import plan
from templates import cheapest, distances, first_true, longest_window, subsets, topological_order


class TemplatesTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(1)

    def test_first_true(self):
        numbers = [1, 3, 3, 8]
        for target in range(10):
            self.assertEqual(first_true(0, 4, lambda i: numbers[i] >= target), bisect_left(numbers, target))

    def test_longest_window(self):
        for _ in range(200):
            text = "".join(self.rng.choices("abcd", k=8))
            brute = max(j - i for i in range(8) for j in range(i + 1, 9) if len(set(text[i:j])) == j - i)
            self.assertEqual(longest_window(text, lambda c: max(c.values()) <= 1), brute)

    def test_bfs_and_dijkstra_agree_when_every_edge_costs_one(self):
        for _ in range(50):
            graph = {n: self.rng.sample(range(8), 2) for n in range(8)}
            weighted = {n: [(m, 1) for m in near] for n, near in graph.items()}
            self.assertEqual(distances(graph, [0]), cheapest(weighted, 0))

    def test_dijkstra_prefers_the_cheaper_detour(self):
        self.assertEqual(cheapest({"A": [("B", 1), ("C", 10)], "B": [("C", 1)]}, "A")["C"], 2)

    def test_topological_order(self):
        order = topological_order("abcd", [("a", "b"), ("b", "d"), ("c", "d")])
        self.assertLess(order.index("b"), order.index("d"))
        self.assertIsNone(topological_order("ab", [("a", "b"), ("b", "a")]))

    def test_subsets(self):
        self.assertEqual(len({tuple(s) for s in subsets([1, 2, 3, 4])}), 16)

    def test_top_words(self):
        for _ in range(100):
            words = self.rng.choices(["a", "b", "c", "d"], k=9)
            expected = [w for w, _ in sorted(Counter(words).items(), key=lambda p: (-p[1], p[0]))]
            self.assertEqual(top_words(words, 2), expected[:2])

    def test_plan_never_repeats_a_pattern_twice_in_a_row(self):
        flat = [name for week in plan(20) for name in week]
        self.assertTrue(all(a != b for a, b in zip(flat, flat[1:])))


unittest.main()
