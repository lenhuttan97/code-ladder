def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def trace(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        print(f"đoạn {low}-{high}, xem ô {mid} = {items[mid]}")
        if items[mid] == target:
            return
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    print("đoạn rỗng, không có")


if __name__ == "__main__":
    prices = [5, 8, 12, 20, 35, 50, 90]
    trace(prices, 35)
    trace(prices, 6)
    print(binary_search(prices, 35), binary_search(prices, 6), binary_search([], 1))
