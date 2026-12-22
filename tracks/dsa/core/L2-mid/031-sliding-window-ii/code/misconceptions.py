from collections import Counter

from solutions import min_window_sum


def k_distinct_keeps_zero(s, k):
    counts, left, best = Counter(), 0, 0
    for right, char in enumerate(s):
        counts[char] += 1
        while len(counts) > k and left <= right:
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


print("zero counts kept:", k_distinct_keeps_zero("abbbb", 1), "expected 4")
print("negative numbers:", min_window_sum([5, -4, 6], 6), "expected 1")
print("dict == dict:", {"a": 1, "b": 0} == {"a": 1})
print("Counter == Counter:", Counter({"a": 1, "b": 0}) == Counter({"a": 1}))
