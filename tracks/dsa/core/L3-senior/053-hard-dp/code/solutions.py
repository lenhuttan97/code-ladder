from functools import cache
from math import inf


def max_coins(balloons: list[int]) -> int:
    values = [1, *balloons, 1]
    size = len(values)
    best = [[0] * size for _ in range(size)]
    for width in range(2, size):
        for left in range(size - width):
            right = left + width
            best[left][right] = max(
                best[left][last] + values[left] * values[last] * values[right] + best[last][right]
                for last in range(left + 1, right)
            )
    return best[0][-1]


def is_match(text: str, pattern: str) -> bool:
    @cache
    def matches(i: int, j: int) -> bool:
        if j == len(pattern):
            return i == len(text)
        first = i < len(text) and pattern[j] in (text[i], ".")
        if j + 1 < len(pattern) and pattern[j + 1] == "*":
            return matches(i, j + 2) or (first and matches(i + 1, j))
        return first and matches(i + 1, j + 1)

    return matches(0, 0)


def is_match_table(text: str, pattern: str) -> bool:
    rows, columns = len(text) + 1, len(pattern) + 1
    table = [[False] * columns for _ in range(rows)]
    table[-1][-1] = True
    for i in range(rows - 1, -1, -1):
        for j in range(columns - 2, -1, -1):
            first = i < len(text) and pattern[j] in (text[i], ".")
            if j + 1 < len(pattern) and pattern[j + 1] == "*":
                table[i][j] = table[i][j + 2] or (first and table[i + 1][j])
            else:
                table[i][j] = first and table[i + 1][j + 1]
    return table[0][0]


def min_cut_cost(length: int, cuts: list[int]) -> int:
    points = [0, *sorted(cuts), length]
    size = len(points)
    cost = [[0] * size for _ in range(size)]
    for width in range(2, size):
        for left in range(size - width):
            right = left + width
            cost[left][right] = points[right] - points[left] + min(
                cost[left][cut] + cost[cut][right] for cut in range(left + 1, right)
            )
    return cost[0][-1]


def wildcard_match(text: str, pattern: str) -> bool:
    row = [True] + [False] * len(pattern)
    for j, symbol in enumerate(pattern, 1):
        row[j] = row[j - 1] and symbol == "*"
    for char in text:
        previous, row = row, [False] * (len(pattern) + 1)
        for j, symbol in enumerate(pattern, 1):
            if symbol == "*":
                row[j] = row[j - 1] or previous[j]
            else:
                row[j] = previous[j - 1] and symbol in (char, "?")
    return row[-1]


def min_palindrome_cuts(text: str) -> int:
    cuts = [-1] + [inf] * len(text)
    for center in range(len(text)):
        for left, right in ((center, center), (center, center + 1)):
            while left >= 0 and right < len(text) and text[left] == text[right]:
                cuts[right + 1] = min(cuts[right + 1], cuts[left] + 1)
                left -= 1
                right += 1
    return max(0, cuts[-1])
