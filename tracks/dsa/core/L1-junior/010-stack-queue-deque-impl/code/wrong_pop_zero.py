n = 10_000
moves = 0
queue = list(range(n))
while queue:
    queue.pop(0)
    moves += len(queue)
print("pop(0) dời:", moves)
print("deque dời:", 0)
