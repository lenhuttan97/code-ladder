from collections import Counter, deque

from solutions import max_sliding_window, min_window


def window_max_never_expires(nums, k):
    result, candidates = [], deque()
    for right, value in enumerate(nums):
        while candidates and nums[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(right)
        if right >= k - 1:
            result.append(nums[candidates[0]])
    return result


def min_window_with_set(s, t):
    best = ""
    for left in range(len(s)):
        for right in range(left + 1, len(s) + 1):
            window = s[left:right]
            if set(t) <= set(window) and (not best or len(window) < len(best)):
                best = window
    return best


print("never expires:", window_max_never_expires([5, 1, 2, 3], 2), "expected", max_sliding_window([5, 1, 2, 3], 2))
print("set instead of counts:", repr(min_window_with_set("abca", "aa")), "expected", repr(min_window("abca", "aa")))
