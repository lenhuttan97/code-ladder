from min_heap import MinHeap


def heapify(values):
    heap = MinHeap()
    heap.items = list(values)
    for i in range(len(heap.items) // 2 - 1, -1, -1):
        heap._sift_down(i)
    return heap


def k_smallest(values, k):
    heap = heapify(values)
    return [heap.pop() for _ in range(k)]


if __name__ == "__main__":
    prices = [40, 10, 30, 50, 20, 60]
    print(heapify(prices).items)
    print(k_smallest(prices, 3))
