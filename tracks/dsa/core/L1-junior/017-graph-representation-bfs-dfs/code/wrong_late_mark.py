from collections import deque

n = 200
graph = {i: [j for j in range(n) if j != i] for i in range(n)}


def pushes(mark_on_push):
    visited, queue, count = {0} if mark_on_push else set(), deque([0]), 1
    while queue:
        current = queue.popleft()
        visited.add(current)
        for neighbor in graph[current]:
            if neighbor not in visited:
                if mark_on_push:
                    visited.add(neighbor)
                queue.append(neighbor)
                count += 1
    return count


print("Đánh dấu khi cho vào:", pushes(True))
print("Đánh dấu khi lấy ra nhiều hơn 1000 lần:", pushes(False) > 1000)
