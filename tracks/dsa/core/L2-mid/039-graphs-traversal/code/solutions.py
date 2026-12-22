from __future__ import annotations

from collections import deque
from collections.abc import Iterable, Iterator

Cell = tuple[int, int]
DIRECTIONS = ((0, 1), (1, 0), (0, -1), (-1, 0))


def neighbors(grid: list[list], row: int, col: int) -> Iterator[Cell]:
    for dr, dc in DIRECTIONS:
        if 0 <= row + dr < len(grid) and 0 <= col + dc < len(grid[0]):
            yield row + dr, col + dc


def num_islands(grid: list[list[str]]) -> int:
    seen: set[Cell] = set()
    islands = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == "0" or (row, col) in seen:
                continue
            islands += 1
            seen.add((row, col))
            stack = [(row, col)]
            while stack:
                for cell in neighbors(grid, *stack.pop()):
                    if grid[cell[0]][cell[1]] == "1" and cell not in seen:
                        seen.add(cell)
                        stack.append(cell)
    return islands


def oranges_rotting(grid: list[list[int]]) -> int:
    grid = [row[:] for row in grid]
    cells = [(row, col) for row in range(len(grid)) for col in range(len(grid[0]))]
    fresh = sum(grid[row][col] == 1 for row, col in cells)
    queue = deque((row, col, 0) for row, col in cells if grid[row][col] == 2)
    minutes = 0
    while queue:
        row, col, minutes = queue.popleft()
        for r, c in neighbors(grid, row, col):
            if grid[r][c] == 1:
                grid[r][c] = 2
                fresh -= 1
                queue.append((r, c, minutes + 1))
    return minutes if fresh == 0 else -1


def max_area_of_island(grid: list[list[int]]) -> int:
    seen: set[Cell] = set()

    def area(row: int, col: int) -> int:
        if grid[row][col] == 0 or (row, col) in seen:
            return 0
        seen.add((row, col))
        return 1 + sum(area(r, c) for r, c in neighbors(grid, row, col))

    return max(area(row, col) for row in range(len(grid)) for col in range(len(grid[0])))


class GraphNode:
    def __init__(self, val: int) -> None:
        self.val = val
        self.neighbors: list[GraphNode] = []


def clone_graph(node: GraphNode | None) -> GraphNode | None:
    copies: dict[GraphNode, GraphNode] = {}

    def clone(original: GraphNode) -> GraphNode:
        if original not in copies:
            copy = copies[original] = GraphNode(original.val)
            copy.neighbors = [clone(neighbor) for neighbor in original.neighbors]
        return copies[original]

    return clone(node) if node else None


def pacific_atlantic(heights: list[list[int]]) -> set[Cell]:
    rows, cols = len(heights), len(heights[0])

    def climb_from(starts: Iterable[Cell]) -> set[Cell]:
        seen = set(starts)
        stack = list(seen)
        while stack:
            row, col = stack.pop()
            for r, c in neighbors(heights, row, col):
                if (r, c) not in seen and heights[r][c] >= heights[row][col]:
                    seen.add((r, c))
                    stack.append((r, c))
        return seen

    pacific = climb_from([(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)])
    atlantic = climb_from([(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)])
    return pacific & atlantic


def capture_surrounded(board: list[list[str]]) -> None:
    rows, cols = len(board), len(board[0])
    stack = [(r, c) for r in range(rows) for c in range(cols)
             if board[r][c] == "O" and (r in (0, rows - 1) or c in (0, cols - 1))]
    safe = set(stack)
    while stack:
        for r, c in neighbors(board, *stack.pop()):
            if board[r][c] == "O" and (r, c) not in safe:
                safe.add((r, c))
                stack.append((r, c))
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == "O" and (r, c) not in safe:
                board[r][c] = "X"


EMPTY_ROOM = 2**31 - 1


def walls_and_gates(rooms: list[list[int]]) -> None:
    """Replace each empty room by its distance to the nearest gate (0); -1 is a wall."""
    queue = deque((r, c) for r in range(len(rooms)) for c in range(len(rooms[0])) if rooms[r][c] == 0)
    while queue:
        row, col = queue.popleft()
        for r, c in neighbors(rooms, row, col):
            if rooms[r][c] == EMPTY_ROOM:
                rooms[r][c] = rooms[row][col] + 1
                queue.append((r, c))
