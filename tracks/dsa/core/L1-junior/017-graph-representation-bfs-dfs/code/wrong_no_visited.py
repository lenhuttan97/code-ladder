from collections import deque

graph = {"A": ["B"], "B": ["A"]}
queue = deque(["A"])
steps = 0
while queue and steps < 1000:
    steps += 1
    queue.extend(graph[queue.popleft()])
print("Dừng ở bước", steps, "vẫn còn", len(queue), "đỉnh chờ")
