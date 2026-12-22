from collections import Counter


def character_replacement(s: str, k: int) -> int:
    counts: Counter[str] = Counter()
    left = 0
    best = 0
    for right, char in enumerate(s):
        counts[char] += 1
        while (right - left + 1) - max(counts.values()) > k:
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


def check_inclusion(pattern: str, text: str) -> bool:
    size = len(pattern)
    if size > len(text):
        return False
    need = Counter(pattern)
    window = Counter(text[:size])
    if window == need:
        return True
    for right in range(size, len(text)):
        window[text[right]] += 1
        window[text[right - size]] -= 1
        if window == need:
            return True
    return False


def longest_with_k_distinct(s: str, k: int) -> int:
    counts: Counter[str] = Counter()
    left = 0
    best = 0
    for right, char in enumerate(s):
        counts[char] += 1
        while len(counts) > k:
            counts[s[left]] -= 1
            if counts[s[left]] == 0:
                del counts[s[left]]
            left += 1
        best = max(best, right - left + 1)
    return best


def min_window_sum(nums: list[int], target: int) -> int:
    """Length of the shortest run of positive numbers with sum >= target, or 0."""
    left = 0
    total = 0
    best = len(nums) + 1
    for right, value in enumerate(nums):
        total += value
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return best if best <= len(nums) else 0
