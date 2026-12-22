from collections import deque


def fewest_steps(grid):
    rows, columns = len(grid), len(grid[0])
    steps = {(0, 0): 0}
    queue = deque([(0, 0)])
    while queue:
        row, column = queue.popleft()
        for next_row, next_column in [(row + 1, column), (row - 1, column), (row, column + 1), (row, column - 1)]:
            inside = 0 <= next_row < rows and 0 <= next_column < columns
            if inside and grid[next_row][next_column] == "." and (next_row, next_column) not in steps:
                steps[(next_row, next_column)] = steps[(row, column)] + 1
                queue.append((next_row, next_column))
    return steps.get((rows - 1, columns - 1))


print(fewest_steps(["..#", "#..", "..."]))
assert fewest_steps([".#", "#."]) is None
