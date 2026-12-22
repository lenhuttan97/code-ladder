from templates import distances, longest_window

roads = {"A": ["B", "C"], "B": ["C"], "C": []}
costs = {("A", "B"): 1, ("B", "C"): 1, ("A", "C"): 10}
print("BFS says C is", distances(roads, ["A"])["C"], "edge away, but that edge costs", costs["A", "C"])
print("distinct letters:", longest_window("abcabb", lambda counts: max(counts.values()) <= 1))
