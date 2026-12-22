import heapq

heap = [5, 1, 4, 2, 3]
heapq.heapify(heap)
print("heap is not sorted:", heap)


def k_largest_wrong_side(nums, k):
    heap = []
    for value in nums:
        heapq.heappush(heap, -value)
        if len(heap) > k:
            heapq.heappop(heap)
    return sorted(-value for value in heap)


print("wrong side kept:", k_largest_wrong_side([5, 1, 4, 2, 3], 2), "expected [4, 5]")

try:
    tasks = []
    heapq.heappush(tasks, (1, {"name": "a"}))
    heapq.heappush(tasks, (1, {"name": "b"}))
except TypeError as error:
    print("TypeError:", error)
