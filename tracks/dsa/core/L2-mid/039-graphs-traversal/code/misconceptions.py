from collections import deque

from solutions import neighbors


def pushes(grid, mark_when_pushed):
    seen, queue, count = {(0, 0)}, deque([(0, 0)]), 1
    while queue:
        cell = queue.popleft()
        if not mark_when_pushed:
            seen.add(cell)
        for other in neighbors(grid, *cell):
            if other not in seen:
                if mark_when_pushed:
                    seen.add(other)
                queue.append(other)
                count += 1
    return count


grid = [[1] * 8 for _ in range(8)]
print("64 cells, mark when pushed:", pushes(grid, True), "pushes")
print("64 cells, mark when popped:", pushes(grid, False), "pushes")

cols = 3
shared = [[0] * cols] * 2
shared[0][0] = 1
print("rows shared:", shared)
