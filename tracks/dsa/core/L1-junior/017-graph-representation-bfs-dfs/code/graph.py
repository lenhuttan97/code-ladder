from collections import deque


def build_graph(edges):
    graph = {}
    for a, b in edges:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)
    return graph


def shortest_path(graph, start, goal):
    came_from = {start: None}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        if current == goal:
            break
        for neighbor in graph[current]:
            if neighbor not in came_from:
                came_from[neighbor] = current
                queue.append(neighbor)
    if goal not in came_from:
        return None
    path = []
    while goal is not None:
        path.append(goal)
        goal = came_from[goal]
    return path[::-1]


def depth_first(graph, start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            depth_first(graph, neighbor, visited)
    return visited


CITY = build_graph([
    ("Nhà", "Chợ"), ("Chợ", "Trường"), ("Nhà", "Công viên"),
    ("Công viên", "Thư viện"), ("Trường", "Thư viện"), ("Thư viện", "Bệnh viện"),
    ("Đảo A", "Đảo B"),
])

if __name__ == "__main__":
    print(CITY["Nhà"])
    print(shortest_path(CITY, "Nhà", "Bệnh viện"))
    print(shortest_path(CITY, "Nhà", "Đảo A"))
    print(depth_first(CITY, "Nhà"))
