# module: one short, tested template per pattern of the course.
import heapq
from collections import defaultdict, deque


def first_true(low, high, is_ok):
    """Binary search: smallest value in [low, high) where is_ok holds, else high."""
    while low < high:
        middle = (low + high) // 2
        if is_ok(middle):
            high = middle
        else:
            low = middle + 1
    return low


def longest_window(items, is_valid):
    """Sliding window: longest run whose counts stay valid."""
    counts, start, best = defaultdict(int), 0, 0
    for end, item in enumerate(items):
        counts[item] += 1
        while not is_valid(counts):
            counts[items[start]] -= 1
            start += 1
        best = max(best, end - start + 1)
    return best


def distances(graph, sources):
    """BFS from one or many sources: fewest edges to each reachable node."""
    distance = dict.fromkeys(sources, 0)
    queue = deque(sources)
    while queue:
        node = queue.popleft()
        for near in graph.get(node, ()):
            if near not in distance:
                distance[near] = distance[node] + 1
                queue.append(near)
    return distance


def cheapest(graph, source):
    """Dijkstra: graph[node] = [(neighbour, cost >= 0), ...]."""
    done, queue = {}, [(0, source)]
    while queue:
        cost, node = heapq.heappop(queue)
        if node in done:
            continue
        done[node] = cost
        for near, extra in graph.get(node, ()):
            heapq.heappush(queue, (cost + extra, near))
    return done


def topological_order(nodes, edges):
    """Kahn: an order where a comes before b for every edge (a, b), or None if there is a cycle."""
    blocked, after = dict.fromkeys(nodes, 0), defaultdict(list)
    for a, b in edges:
        after[a].append(b)
        blocked[b] += 1
    ready = deque(node for node in nodes if blocked[node] == 0)
    order = []
    while ready:
        node = ready.popleft()
        order.append(node)
        for near in after[node]:
            blocked[near] -= 1
            if blocked[near] == 0:
                ready.append(near)
    return order if len(order) == len(blocked) else None


def subsets(items):
    """Backtracking: choose, explore, undo."""
    chosen, result = [], []

    def explore(index):
        if index == len(items):
            result.append(chosen.copy())
            return
        explore(index + 1)
        chosen.append(items[index])
        explore(index + 1)
        chosen.pop()

    explore(0)
    return result
