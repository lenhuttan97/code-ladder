def lower_bound(items, target):
    low, high = 0, len(items)
    while low < high:
        mid = (low + high) // 2
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


def search_recursive(items, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return search_recursive(items, target, mid + 1, high)
    return search_recursive(items, target, low, mid - 1)


if __name__ == "__main__":
    scores = [1, 3, 3, 3, 7]
    print([lower_bound(scores, target) for target in [0, 3, 5, 9]])
    print(search_recursive(scores, 7, 0, len(scores) - 1))
