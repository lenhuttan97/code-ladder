from collections import Counter


def contains_duplicate(nums: list[int]) -> bool:
    return len(set(nums)) != len(nums)


def is_anagram(s: str, t: str) -> bool:
    return len(s) == len(t) and Counter(s) == Counter(t)


def two_sum(nums: list[int], target: int) -> list[int]:
    index_by_value: dict[int, int] = {}
    for i, n in enumerate(nums):
        j = index_by_value.get(target - n)
        if j is not None:
            return [j, i]
        index_by_value[n] = i
    return []


if __name__ == "__main__":
    assert contains_duplicate([1, 2, 3, 1])
    assert not contains_duplicate([1, 2, 3])
    assert not contains_duplicate([])
    assert contains_duplicate([1, 1])
    assert contains_duplicate([1, 2, 3, 3])

    assert is_anagram("listen", "silent")
    assert not is_anagram("rat", "car")
    assert not is_anagram("ab", "abc")
    assert is_anagram("", "")
    assert not is_anagram("aab", "abb")

    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-1, -2, -3, -4], -6) == [1, 3]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([1, 2], 10) == []

    print("Python: all checks passed")
