import random


def count_inversions(items):
    """Return (sorted items, number of inversions)."""
    if len(items) <= 1:
        return items[:], 0
    middle = len(items) // 2
    left, left_count = count_inversions(items[:middle])
    right, right_count = count_inversions(items[middle:])
    merged = []
    count = left_count + right_count
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            count += len(left) - i
            j += 1
    return merged + left[i:] + right[j:], count


print(count_inversions([3, 1, 2])[1])
print(count_inversions([4, 3, 2, 1])[1])

rng = random.Random(14)
for _ in range(500):
    items = [rng.randrange(8) for _ in range(rng.randrange(10))]
    slow = sum(items[i] > items[j] for i in range(len(items)) for j in range(i + 1, len(items)))
    assert count_inversions(items) == (sorted(items), slow)
