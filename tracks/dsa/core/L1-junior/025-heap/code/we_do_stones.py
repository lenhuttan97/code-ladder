import heapq


def last_stone(stones):
    heap = [-stone for stone in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        heaviest = -heapq.heappop(heap)
        second = -heapq.heappop(heap)
        if heaviest > second:
            heapq.heappush(heap, -(heaviest - second))
    return -heap[0] if heap else 0


if __name__ == "__main__":
    print(last_stone([2, 7, 4, 1, 8, 1]), last_stone([3, 3]))
