def quick_sort(items):
    if len(items) <= 1:
        return items
    pivot = items[0]
    small = [x for x in items if x <= pivot]
    large = [x for x in items if x > pivot]
    return quick_sort(small) + quick_sort(large)


print(quick_sort([3, 1, 2]))
