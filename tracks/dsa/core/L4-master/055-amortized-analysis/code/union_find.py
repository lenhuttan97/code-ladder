import random


class UnionFind:
    def __init__(self, size, by_size=True, compress=True):
        self.parent = list(range(size))
        self.size = [1] * size
        self.by_size, self.compress = by_size, compress
        self.steps = 0

    def find(self, item):
        root = item
        while self.parent[root] != root:
            root = self.parent[root]
            self.steps += 1
        if self.compress:
            while self.parent[item] != root:
                self.parent[item], item = root, self.parent[item]
        return root

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return
        if self.by_size and self.size[a] > self.size[b]:
            a, b = b, a
        self.parent[a] = b
        self.size[b] += self.size[a]


def chain(size):
    return [(0, item) for item in range(1, size)]


def tournament(size):
    """Merge equal groups: pairs, then fours, then eights."""
    pairs, width = [], 1
    while width < size:
        pairs += [(start, start + width) for start in range(0, size, 2 * width)]
        width *= 2
    return pairs


def steps_per_find(merges, size, **options):
    groups = UnionFind(size, **options)
    for a, b in merges(size):
        groups.union(a, b)
    groups.steps = 0
    rng = random.Random(1)
    for _ in range(5 * size):
        groups.find(rng.randrange(size))
    return groups.steps / (5 * size)


if __name__ == "__main__":
    variants = {"plain": (False, False), "by size": (True, False), "compress": (False, True), "both": (True, True)}
    for merges in (chain, tournament):
        for size in (1024, 4096):
            line = [f"{name} {steps_per_find(merges, size, by_size=s, compress=c):.2f}"
                    for name, (s, c) in variants.items()]
            print(f"{merges.__name__} n={size}: " + ", ".join(line))
