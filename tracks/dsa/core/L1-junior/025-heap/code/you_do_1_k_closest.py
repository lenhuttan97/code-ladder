import heapq


def k_closest(numbers, target, k):
    return sorted(heapq.nsmallest(k, numbers, key=lambda n: abs(n - target)))


print(k_closest([1, 9, 4, 6], 5, 2))
