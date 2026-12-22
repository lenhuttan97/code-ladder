from collections import Counter, deque


def trap(heights: list[int]) -> int:
    left, right = 0, len(heights) - 1
    highest_left = highest_right = water = 0
    while left < right:
        if heights[left] < heights[right]:
            highest_left = max(highest_left, heights[left])
            water += highest_left - heights[left]
            left += 1
        else:
            highest_right = max(highest_right, heights[right])
            water += highest_right - heights[right]
            right -= 1
    return water


def max_sliding_window(nums: list[int], k: int) -> list[int]:
    result = []
    candidates: deque[int] = deque()
    for right, value in enumerate(nums):
        while candidates and nums[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(right)
        if candidates[0] <= right - k:
            candidates.popleft()
        if right >= k - 1:
            result.append(nums[candidates[0]])
    return result


def min_window(s: str, t: str) -> str:
    if not t:
        return ""
    need = Counter(t)
    missing = len(t)
    best_start, best_length = 0, len(s) + 1
    left = 0
    for right, char in enumerate(s):
        if need[char] > 0:
            missing -= 1
        need[char] -= 1
        while missing == 0:
            if right - left + 1 < best_length:
                best_start, best_length = left, right - left + 1
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return s[best_start:best_start + best_length] if best_length <= len(s) else ""


def trap_with_arrays(heights: list[int]) -> int:
    size = len(heights)
    highest_left, highest_right = [0] * size, [0] * size
    for i in range(1, size):
        highest_left[i] = max(highest_left[i - 1], heights[i - 1])
        highest_right[-i - 1] = max(highest_right[-i], heights[-i])
    return sum(max(0, min(a, b) - h) for a, b, h in zip(highest_left, highest_right, heights))


def longest_within_limit(nums: list[int], limit: int) -> int:
    largest: deque[int] = deque()
    smallest: deque[int] = deque()
    left = best = 0
    for right, value in enumerate(nums):
        while largest and nums[largest[-1]] <= value:
            largest.pop()
        while smallest and nums[smallest[-1]] >= value:
            smallest.pop()
        largest.append(right)
        smallest.append(right)
        while nums[largest[0]] - nums[smallest[0]] > limit:
            left += 1
            if largest[0] < left:
                largest.popleft()
            if smallest[0] < left:
                smallest.popleft()
        best = max(best, right - left + 1)
    return best
