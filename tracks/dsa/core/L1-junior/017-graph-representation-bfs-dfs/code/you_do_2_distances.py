from collections import deque

from graph import CITY


def distances(graph, start):
    result = {start: 0}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for neighbor in graph[current]:
            if neighbor not in result:
                result[neighbor] = result[current] + 1
                queue.append(neighbor)
    return result


if __name__ == "__main__":
    print(distances(CITY, "Nhà"))
