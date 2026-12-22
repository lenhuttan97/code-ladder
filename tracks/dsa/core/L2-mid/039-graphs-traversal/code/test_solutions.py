import random
import unittest

from solutions import (
    EMPTY_ROOM, GraphNode, capture_surrounded, clone_graph, max_area_of_island, neighbors, num_islands,
    oranges_rotting, pacific_atlantic, walls_and_gates,
)


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(13)

    def grids(self, values):
        for _ in range(200):
            rows, cols = self.rng.randint(1, 4), self.rng.randint(1, 4)
            yield [[self.rng.choice(values) for _ in range(cols)] for _ in range(rows)]

    @staticmethod
    def cells(grid):
        return [(r, c) for r in range(len(grid)) for c in range(len(grid[0]))]

    def regions(self, grid, inside):
        """Grow labels until nothing changes: slow, but obviously correct."""
        label = {cell: i for i, cell in enumerate(self.cells(grid)) if grid[cell[0]][cell[1]] == inside}
        changed = True
        while changed:
            changed = False
            for cell in label:
                for other in neighbors(grid, *cell):
                    if other in label and label[other] < label[cell]:
                        label[cell], changed = label[other], True
        groups = {}
        for cell, i in label.items():
            groups.setdefault(i, set()).add(cell)
        return list(groups.values())

    def distances(self, grid, sources, blocked):
        best = {cell: 0 for cell in sources}
        for _ in self.cells(grid):
            for cell in self.cells(grid):
                if cell not in blocked:
                    options = [best[n] + 1 for n in neighbors(grid, *cell) if n in best]
                    if options:
                        best[cell] = min(options + [best.get(cell, 99)])
        return best

    def test_islands(self):
        for grid in self.grids([0, 1]):
            regions = self.regions(grid, 1)
            self.assertEqual(max_area_of_island(grid), max(map(len, regions), default=0))
            self.assertEqual(num_islands([[str(v) for v in row] for row in grid]), len(regions))

    def test_oranges(self):
        self.assertEqual(oranges_rotting([[0]]), 0)
        self.assertEqual(oranges_rotting([[1]]), -1)
        for grid in self.grids([0, 1, 1, 2]):
            kinds = {v: [c for c in self.cells(grid) if grid[c[0]][c[1]] == v] for v in (0, 1, 2)}
            best = self.distances(grid, kinds[2], set(kinds[0]))
            expected = -1 if any(c not in best for c in kinds[1]) else max((best[c] for c in kinds[1]), default=0)
            self.assertEqual(oranges_rotting(grid), expected)

    def test_walls_and_gates(self):
        for grid in self.grids([-1, 0, EMPTY_ROOM, EMPTY_ROOM]):
            walls = {c for c in self.cells(grid) if grid[c[0]][c[1]] == -1}
            best = self.distances(grid, [c for c in self.cells(grid) if grid[c[0]][c[1]] == 0], walls)
            expected = [[-1 if (r, c) in walls else best.get((r, c), EMPTY_ROOM) for c in range(len(grid[0]))]
                        for r in range(len(grid))]
            walls_and_gates(grid)
            self.assertEqual(grid, expected)

    def test_capture(self):
        for grid in self.grids(["X", "O"]):
            expected = [row[:] for row in grid]
            for region in self.regions(grid, "O"):
                if all(0 < r < len(grid) - 1 and 0 < c < len(grid[0]) - 1 for r, c in region):
                    for r, c in region:
                        expected[r][c] = "X"
            capture_surrounded(grid)
            self.assertEqual(grid, expected)

    def test_pacific_atlantic(self):
        for grid in self.grids(range(5)):
            def reach(cell):
                seen, stack = {cell}, [cell]
                while stack:
                    r, c = stack.pop()
                    for n in neighbors(grid, r, c):
                        if n not in seen and grid[n[0]][n[1]] <= grid[r][c]:
                            seen.add(n)
                            stack.append(n)
                return seen
            brute = set()
            for cell in self.cells(grid):
                seen = reach(cell)
                if any(r == 0 or c == 0 for r, c in seen) and any(
                        r == len(grid) - 1 or c == len(grid[0]) - 1 for r, c in seen):
                    brute.add(cell)
            self.assertEqual(pacific_atlantic(grid), brute)

    def test_clone_graph(self):
        a, b, c = GraphNode(1), GraphNode(2), GraphNode(3)
        a.neighbors, b.neighbors, c.neighbors = [b, c], [a, c], [a, b]
        copy = clone_graph(a)
        self.assertEqual([n.val for n in copy.neighbors], [2, 3])
        self.assertIs(copy.neighbors[0].neighbors[0], copy)
        self.assertFalse({copy, *copy.neighbors} & {a, b, c})
        self.assertIsNone(clone_graph(None))


if __name__ == "__main__":
    unittest.main()
