from bisect import bisect_right
from collections import defaultdict


def min_eating_speed(piles: list[int], hours: int) -> int:
    def can_finish(speed: int) -> bool:
        return sum((pile + speed - 1) // speed for pile in piles) <= hours

    low, high = 1, max(piles)
    while low < high:
        middle = (low + high) // 2
        if can_finish(middle):
            high = middle
        else:
            low = middle + 1
    return low


def find_min_rotated(nums: list[int]) -> int:
    low, high = 0, len(nums) - 1
    while low < high:
        middle = (low + high) // 2
        if nums[middle] > nums[high]:
            low = middle + 1
        else:
            high = middle
    return nums[low]


def search_rotated(nums: list[int], target: int) -> int:
    low, high = 0, len(nums) - 1
    while low <= high:
        middle = (low + high) // 2
        if nums[middle] == target:
            return middle
        if nums[low] <= nums[middle]:
            if nums[low] <= target < nums[middle]:
                high = middle - 1
            else:
                low = middle + 1
        elif nums[middle] < target <= nums[high]:
            low = middle + 1
        else:
            high = middle - 1
    return -1


class TimeMap:
    def __init__(self) -> None:
        self._times: defaultdict[str, list[int]] = defaultdict(list)
        self._values: defaultdict[str, list[str]] = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self._times[key].append(timestamp)
        self._values[key].append(value)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self._times:
            return ""
        i = bisect_right(self._times[key], timestamp)
        return self._values[key][i - 1] if i > 0 else ""


def ship_capacity(weights: list[int], days: int) -> int:
    def fits(capacity: int) -> bool:
        used_days, load = 1, 0
        for weight in weights:
            if load + weight > capacity:
                used_days += 1
                load = 0
            load += weight
        return used_days <= days

    low, high = max(weights), sum(weights)
    while low < high:
        middle = (low + high) // 2
        if fits(middle):
            high = middle
        else:
            low = middle + 1
    return low
