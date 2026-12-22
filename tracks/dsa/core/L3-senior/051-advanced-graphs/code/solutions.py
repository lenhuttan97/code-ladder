import heapq
from collections import defaultdict, deque
from math import inf


def network_delay(times: list[list[int]], n: int, start: int) -> int:
    graph = defaultdict(list)
    for source, target, cost in times:
        graph[source].append((target, cost))
    done: dict[int, int] = {}
    heap = [(0, start)]
    while heap:
        distance, node = heapq.heappop(heap)
        if node in done:
            continue
        done[node] = distance
        for target, cost in graph[node]:
            if target not in done:
                heapq.heappush(heap, (distance + cost, target))
    return max(done.values()) if len(done) == n else -1


def min_cost_connect(points: list[list[int]]) -> int:
    cheapest = {i: inf for i in range(len(points))}
    cheapest[0] = 0
    total = 0
    while cheapest:
        node = min(cheapest, key=cheapest.get)
        total += cheapest.pop(node)
        for other in cheapest:
            distance = abs(points[node][0] - points[other][0]) + abs(points[node][1] - points[other][1])
            cheapest[other] = min(cheapest[other], distance)
    return total


def find_cheapest_price(n: int, flights: list[list[int]], start: int, end: int, stops: int) -> int:
    cost = [inf] * n
    cost[start] = 0
    for _ in range(stops + 1):
        updated = cost[:]
        for source, target, price in flights:
            updated[target] = min(updated[target], cost[source] + price)
        cost = updated
    return cost[end] if cost[end] < inf else -1


def swim_in_water(grid: list[list[int]]) -> int:
    size = len(grid)
    heap = [(grid[0][0], 0, 0)]
    seen = {(0, 0)}
    while True:
        time, row, column = heapq.heappop(heap)
        if row == column == size - 1:
            return time
        for r, c in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
            if 0 <= r < size and 0 <= c < size and (r, c) not in seen:
                seen.add((r, c))
                heapq.heappush(heap, (max(time, grid[r][c]), r, c))


def alien_order(words: list[str]) -> str:
    following = {char: set() for word in words for char in word}
    for first, second in zip(words, words[1:]):
        for a, b in zip(first, second):
            if a != b:
                following[a].add(b)
                break
        else:
            if len(first) > len(second):
                return ""
    blocked = {char: 0 for char in following}
    for targets in following.values():
        for char in targets:
            blocked[char] += 1
    ready = deque(char for char, count in blocked.items() if count == 0)
    order = []
    while ready:
        char = ready.popleft()
        order.append(char)
        for target in following[char]:
            blocked[target] -= 1
            if blocked[target] == 0:
                ready.append(target)
    return "".join(order) if len(order) == len(following) else ""


def find_itinerary(tickets: list[list[str]]) -> list[str]:
    flights = defaultdict(list)
    for source, target in sorted(tickets, reverse=True):
        flights[source].append(target)
    route = []
    stack = ["JFK"]
    while stack:
        while flights[stack[-1]]:
            stack.append(flights[stack[-1]].pop())
        route.append(stack.pop())
    return route[::-1]


def ladder_length(begin: str, end: str, words: list[str]) -> int:
    by_pattern = defaultdict(list)
    for word in words:
        for i in range(len(word)):
            by_pattern[word[:i] + "*" + word[i + 1:]].append(word)
    queue = deque([(begin, 1)])
    seen = {begin}
    while queue:
        word, length = queue.popleft()
        if word == end:
            return length
        for i in range(len(word)):
            for neighbour in by_pattern[word[:i] + "*" + word[i + 1:]]:
                if neighbour not in seen:
                    seen.add(neighbour)
                    queue.append((neighbour, length + 1))
    return 0
