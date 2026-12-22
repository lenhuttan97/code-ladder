def max_one_by_one(items, start=0, depth=1):
    if start == len(items) - 1:
        return items[start], depth
    rest, deepest = max_one_by_one(items, start + 1, depth + 1)
    return max(items[start], rest), deepest


def max_by_halves(items, low, high, depth=1):
    if low == high:
        return items[low], depth
    middle = (low + high) // 2
    left, left_depth = max_by_halves(items, low, middle, depth + 1)
    right, right_depth = max_by_halves(items, middle + 1, high, depth + 1)
    return max(left, right), max(left_depth, right_depth)


if __name__ == "__main__":
    print(max_one_by_one([3, 9, 2, 7]))
    print(max_by_halves([3, 9, 2, 7], 0, 3))
    numbers = list(range(512))
    print("Từng phần tử, sâu", max_one_by_one(numbers)[1])
    print("Chia đôi, sâu", max_by_halves(numbers, 0, 511)[1])
