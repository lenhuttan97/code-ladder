import heapq

heap = [-value for value in [4, 9, 7]]
heapq.heapify(heap)
print(-heapq.heappop(heap))
