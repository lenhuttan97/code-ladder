comparisons = 0


def partition(items, low, high):
    global comparisons
    boundary = low
    for i in range(low, high):
        comparisons += 1
        if items[i] < items[high]:
            items[i], items[boundary] = items[boundary], items[i]
            boundary += 1
    items[boundary], items[high] = items[high], items[boundary]
    return boundary


def quick_sort(items, low, high):
    if low < high:
        pivot = partition(items, low, high)
        quick_sort(items, low, pivot - 1)
        quick_sort(items, pivot + 1, high)


quick_sort(list(range(200)), 0, 199)
print(comparisons)
