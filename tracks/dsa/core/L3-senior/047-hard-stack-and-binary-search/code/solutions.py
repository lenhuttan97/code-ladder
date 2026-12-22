from math import inf


def largest_rectangle(heights: list[int]) -> int:
    best = 0
    waiting: list[int] = []
    for right in range(len(heights) + 1):
        height = heights[right] if right < len(heights) else 0
        while waiting and heights[waiting[-1]] >= height:
            shortest = heights[waiting.pop()]
            left = waiting[-1] if waiting else -1
            best = max(best, shortest * (right - left - 1))
        waiting.append(right)
    return best


def find_median(a: list[int], b: list[int]) -> float:
    if len(a) > len(b):
        a, b = b, a
    total = len(a) + len(b)
    if total == 0:
        raise ValueError("both arrays are empty")
    half = (total + 1) // 2
    low, high = 0, len(a)
    while True:
        from_a = (low + high) // 2
        from_b = half - from_a
        a_left = a[from_a - 1] if from_a > 0 else -inf
        a_right = a[from_a] if from_a < len(a) else inf
        b_left = b[from_b - 1] if from_b > 0 else -inf
        b_right = b[from_b] if from_b < len(b) else inf
        if a_left > b_right:
            high = from_a - 1
        elif b_left > a_right:
            low = from_a + 1
        elif total % 2:
            return max(a_left, b_left)
        else:
            return (max(a_left, b_left) + min(a_right, b_right)) / 2


def maximal_rectangle(matrix: list[str]) -> int:
    if not matrix:
        return 0
    best = 0
    heights = [0] * len(matrix[0])
    for row in matrix:
        heights = [height + 1 if cell == "1" else 0 for height, cell in zip(heights, row)]
        best = max(best, largest_rectangle(heights))
    return best


def min_largest_sum(nums: list[int], parts: int) -> int:
    def parts_needed(limit: int) -> int:
        count, current = 1, 0
        for value in nums:
            if current + value > limit:
                count += 1
                current = 0
            current += value
        return count

    low, high = max(nums), sum(nums)
    while low < high:
        middle = (low + high) // 2
        if parts_needed(middle) <= parts:
            high = middle
        else:
            low = middle + 1
    return low


def count_visible(heights: list[int]) -> list[int]:
    result = [0] * len(heights)
    stack: list[int] = []
    for i in range(len(heights) - 1, -1, -1):
        while stack and stack[-1] < heights[i]:
            stack.pop()
            result[i] += 1
        if stack:
            result[i] += 1
        stack.append(heights[i])
    return result
