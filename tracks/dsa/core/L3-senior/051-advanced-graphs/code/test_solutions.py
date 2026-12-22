import random
import unittest
from itertools import combinations, permutations
from math import inf

from solutions import (alien_order, find_cheapest_price, find_itinerary, ladder_length, min_cost_connect,
                       network_delay, swim_in_water)


class SolutionsTest(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(51)

    def edges(self, nodes):
        pairs = list(permutations(nodes, 2))
        return [[a, b, self.rng.randint(1, 9)] for a, b in self.rng.sample(pairs, self.rng.randint(0, len(pairs)))]

    def test_network_delay(self):
        for _ in range(300):
            n = self.rng.randint(1, 5)
            times = self.edges(range(1, n + 1))
            distance = {i: 0 if i == 1 else inf for i in range(1, n + 1)}
            for _ in range(n):
                for a, b, cost in times:
                    distance[b] = min(distance[b], distance[a] + cost)
            worst = max(distance.values())
            self.assertEqual(network_delay(times, n, 1), -1 if worst == inf else worst)

    def test_connect_points(self):
        for _ in range(100):
            points = [[self.rng.randint(0, 9), self.rng.randint(0, 9)] for _ in range(self.rng.randint(1, 5))]
            pairs = list(combinations(range(len(points)), 2))
            best = inf
            for tree in combinations(pairs, len(points) - 1):
                reached = {0}
                for _ in points:
                    reached |= {x for edge in tree if reached & set(edge) for x in edge}
                if len(reached) == len(points):
                    best = min(best, sum(abs(points[a][0] - points[b][0]) + abs(points[a][1] - points[b][1])
                                         for a, b in tree))
            self.assertEqual(min_cost_connect(points), best)

    def test_cheapest_price(self):
        for _ in range(300):
            flights = self.edges(range(4))
            prices = {(a, b): p for a, b, p in flights}
            stops = self.rng.randint(0, 2)
            brute = min((sum(prices.get(leg, inf) for leg in zip((0, *middle), (*middle, 3)))
                         for count in range(stops + 1) for middle in permutations((1, 2), count)), default=inf)
            self.assertEqual(find_cheapest_price(4, flights, 0, 3, stops), -1 if brute == inf else brute)

    def test_swim(self):
        for _ in range(100):
            size = self.rng.randint(1, 4)
            numbers = self.rng.sample(range(size * size), size * size)
            grid = [numbers[i * size:(i + 1) * size] for i in range(size)]

            def reachable(time):
                reached, stack = set(), [(0, 0)]
                while stack:
                    r, c = stack.pop()
                    if 0 <= r < size and 0 <= c < size and (r, c) not in reached and grid[r][c] <= time:
                        reached.add((r, c))
                        stack += [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
                return (size - 1, size - 1) in reached

            self.assertEqual(swim_in_water(grid), next(t for t in range(size * size) if reachable(t)))

    def test_alien_order(self):
        for _ in range(300):
            words = ["".join(self.rng.choices("abc", k=self.rng.randint(1, 3))) for _ in range(3)]
            letters = sorted(set("".join(words)))
            valid = {"".join(p) for p in permutations(letters)
                     if words == sorted(words, key=lambda word: [p.index(c) for c in word])}
            result = alien_order(words)
            self.assertTrue(result in valid if valid else result == "")

    def test_itinerary(self):
        for _ in range(200):
            route = ["JFK"] + self.rng.choices(["JFK", "AAA", "BBB"], k=self.rng.randint(1, 5))
            tickets = [list(leg) for leg in zip(route, route[1:])]
            self.rng.shuffle(tickets)
            routes = [["JFK"] + [t[1] for t in order] for order in permutations(tickets)
                      if order[0][0] == "JFK" and all(a[1] == b[0] for a, b in zip(order, order[1:]))]
            self.assertEqual(find_itinerary(tickets), min(routes))

    def test_ladder(self):
        self.assertEqual(ladder_length("cat", "dog", ["cot", "cog", "dog", "car"]), 4)
        self.assertEqual(ladder_length("cat", "dog", ["cot", "cog"]), 0)


if __name__ == "__main__":
    unittest.main()
