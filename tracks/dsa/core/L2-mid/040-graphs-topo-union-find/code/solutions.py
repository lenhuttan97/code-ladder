from collections import deque


def find_order(courses: int, prerequisites: list[list[int]]) -> list[int]:
    unlocks: list[list[int]] = [[] for _ in range(courses)]
    missing = [0] * courses
    for course, required in prerequisites:
        unlocks[required].append(course)
        missing[course] += 1
    ready = deque(course for course in range(courses) if missing[course] == 0)
    order = []
    while ready:
        done = ready.popleft()
        order.append(done)
        for course in unlocks[done]:
            missing[course] -= 1
            if missing[course] == 0:
                ready.append(course)
    return order if len(order) == courses else []


def can_finish(courses: int, prerequisites: list[list[int]]) -> bool:
    return len(find_order(courses, prerequisites)) == courses


class UnionFind:
    def __init__(self, size: int) -> None:
        self._parent = list(range(size))
        self._size = [1] * size
        self.groups = size

    def find(self, item: int) -> int:
        while self._parent[item] != item:
            self._parent[item] = self._parent[self._parent[item]]
            item = self._parent[item]
        return item

    def union(self, a: int, b: int) -> bool:
        """Merge two groups; return False when they were already one."""
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self._size[a] < self._size[b]:
            a, b = b, a
        self._parent[b] = a
        self._size[a] += self._size[b]
        self.groups -= 1
        return True


def find_redundant_connection(edges: list[list[int]]) -> list[int]:
    groups = UnionFind(len(edges) + 1)
    for a, b in edges:
        if not groups.union(a, b):
            return [a, b]
    return []


def count_components(n: int, edges: list[list[int]]) -> int:
    groups = UnionFind(n)
    for a, b in edges:
        groups.union(a, b)
    return groups.groups


def valid_tree(n: int, edges: list[list[int]]) -> bool:
    return len(edges) == n - 1 and count_components(n, edges) == 1
