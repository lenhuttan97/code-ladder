import heapq

k = 2
heap = []
for number in [5, 9, 7]:
    heapq.heappush(heap, -number)
    if len(heap) > k:
        heapq.heappop(heap)
print(sorted(-x for x in heap))
