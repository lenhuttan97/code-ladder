import heapq

from solutions import MedianFinder, from_values, reverse_k_group, to_values


def heap_of_nodes(lists):
    heap = [(node.value, node) for node in lists]
    heapq.heapify(heap)
    return heap


class MedianWithoutExchange:
    """Balances the sizes but never compares a new value with the other half."""

    def __init__(self):
        self.low, self.high = [], []

    def add(self, value):
        if len(self.low) == len(self.high):
            heapq.heappush(self.low, -value)
        else:
            heapq.heappush(self.high, value)

    def median(self):
        return -self.low[0] if len(self.low) > len(self.high) else (self.high[0] - self.low[0]) / 2


def reverse_every_group(values, k):
    return [v for i in range(0, len(values), k) for v in reversed(values[i:i + k])]


try:
    heap_of_nodes([from_values([1]), from_values([1])])
except TypeError as error:
    print("TypeError:", error)

wrong, right = MedianWithoutExchange(), MedianFinder()
for value in (5, 1, 9):
    wrong.add(value)
    right.add(value)
print("no exchange:", wrong.median(), "expected", right.median())
print("short last group:", reverse_every_group([1, 2, 3, 4, 5], 3),
      "expected", to_values(reverse_k_group(from_values([1, 2, 3, 4, 5]), 3)))
