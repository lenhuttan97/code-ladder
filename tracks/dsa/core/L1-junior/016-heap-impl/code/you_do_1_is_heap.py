def is_min_heap(items):
    return all(items[(i - 1) // 2] <= items[i] for i in range(1, len(items)))


if __name__ == "__main__":
    print(is_min_heap([2, 5, 3, 9, 6]))
    print(is_min_heap([2, 5, 3, 4]))
