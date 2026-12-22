import heapq
from math import inf

from solutions import find_cheapest_price, find_itinerary, network_delay


def delay_marking_on_push(times, n, start):
    graph = {i: [] for i in range(1, n + 1)}
    for source, target, cost in times:
        graph[source].append((target, cost))
    distance, heap = {start: 0}, [(0, start)]
    while heap:
        total, node = heapq.heappop(heap)
        for target, cost in graph[node]:
            if target not in distance:
                distance[target] = total + cost
                heapq.heappush(heap, (total + cost, target))
    return max(distance.values())


def price_updating_in_place(n, flights, start, end, stops):
    cost = [inf] * n
    cost[start] = 0
    for _ in range(stops + 1):
        for source, target, price in flights:
            cost[target] = min(cost[target], cost[source] + price)
    return cost[end]


def greedy_itinerary(tickets):
    left, route = sorted(tickets), ["JFK"]
    while following := next((t for t in left if t[0] == route[-1]), None):
        left.remove(following)
        route.append(following[1])
    return route


roads = [[1, 2, 10], [1, 3, 1], [3, 2, 1]]
print("marked on push:", delay_marking_on_push(roads, 3, 1), "expected", network_delay(roads, 3, 1))
flights = [[0, 1, 1], [1, 2, 1], [0, 2, 9]]
print("updated in place:", price_updating_in_place(3, flights, 0, 2, 0), "expected",
      find_cheapest_price(3, flights, 0, 2, 0))
tickets = [["JFK", "AAA"], ["JFK", "BBB"], ["BBB", "JFK"]]
print("greedy route:", greedy_itinerary(tickets), "expected", find_itinerary(tickets))
