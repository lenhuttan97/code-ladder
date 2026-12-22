"""Check BFS and DFS against a slow closure on random graphs."""
import random

from graph import build_graph, depth_first, shortest_path
from we_do_regions import count_regions
from you_do_2_distances import distances

rng = random.Random(17)
for _ in range(300):
    n = rng.randint(2, 8)
    edges = [(a, b) for a in range(n) for b in range(a + 1, n) if rng.random() < 0.3]
    graph = build_graph(edges)
    far = {(a, b): 0 if a == b else (1 if b in graph[a] else 99) for a in graph for b in graph}
    for k in graph:
        for a in graph:
            for b in graph:
                far[a, b] = min(far[a, b], far[a, k] + far[k, b])
    for a in graph:
        reachable = {b for b in graph if far[a, b] < 99}
        assert distances(graph, a) == {b: far[a, b] for b in reachable}
        assert set(depth_first(graph, a)) == reachable
        for b in graph:
            path = shortest_path(graph, a, b)
            assert (path is None) == (b not in reachable)
            if path:
                assert len(path) - 1 == far[a, b] and path[0] == a and path[-1] == b
                assert all(y in graph[x] for x, y in zip(path, path[1:]))
    assert count_regions(graph) == len({frozenset(b for b in graph if far[a, b] < 99) for a in graph})
print("OK")
