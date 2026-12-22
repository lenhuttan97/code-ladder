from collections import Counter


def common(a, b):
    return sorted(set(a) & set(b))


def has_close_duplicate(nums, k):
    last_index = {}
    for i, n in enumerate(nums):
        if n in last_index and i - last_index[n] <= k:
            return True
        last_index[n] = i
    return False


def can_build(note, letters):
    available = Counter(letters)
    return all(count <= available[letter] for letter, count in Counter(note).items())


if __name__ == "__main__":
    assert common([1, 2, 2, 5], [2, 5, 9]) == [2, 5]
    assert has_close_duplicate([1, 2, 3, 1], 3)
    assert not has_close_duplicate([1, 2, 3, 1], 2)
    assert can_build("aab", "baa")
    assert not can_build("aab", "ab")
