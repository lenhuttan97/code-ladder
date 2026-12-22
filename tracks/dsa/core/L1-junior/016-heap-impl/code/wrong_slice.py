import heapq

items = [1, 9, 2, 10, 11, 3]
heapq.heapify(items)
print(items[:3])
print(heapq.nsmallest(3, items))
