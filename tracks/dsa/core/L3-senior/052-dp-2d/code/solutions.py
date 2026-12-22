from functools import cache


def unique_paths(rows: int, columns: int) -> int:
    ways = [1] * columns
    for _ in range(1, rows):
        for column in range(1, columns):
            ways[column] += ways[column - 1]
    return ways[-1]


def longest_common_subsequence(a: str, b: str) -> int:
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])
    return table[-1][-1]


def min_distance(a: str, b: str) -> int:
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        for j in range(len(b) + 1):
            if i == 0 or j == 0:
                table[i][j] = i + j
            elif a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1]
            else:
                table[i][j] = 1 + min(table[i - 1][j], table[i][j - 1], table[i - 1][j - 1])
    return table[-1][-1]


def change(amount: int, coins: list[int]) -> int:
    ways = [1] + [0] * amount
    for coin in coins:
        for total in range(coin, amount + 1):
            ways[total] += ways[total - coin]
    return ways[amount]


def find_target_sum_ways(nums: list[int], target: int) -> int:
    ways = {0: 1}
    for value in nums:
        updated: dict[int, int] = {}
        for total, count in ways.items():
            for reached in (total + value, total - value):
                updated[reached] = updated.get(reached, 0) + count
        ways = updated
    return ways.get(target, 0)


def max_profit_with_cooldown(prices: list[int]) -> int:
    holding, sold, resting = float("-inf"), 0, 0
    for price in prices:
        holding, sold, resting = max(holding, resting - price), holding + price, max(resting, sold)
    return max(sold, resting)


def is_interleave(a: str, b: str, c: str) -> bool:
    if len(a) + len(b) != len(c):
        return False

    @cache
    def fits(i: int, j: int) -> bool:
        if i + j == len(c):
            return True
        return (i < len(a) and a[i] == c[i + j] and fits(i + 1, j)) or (
            j < len(b) and b[j] == c[i + j] and fits(i, j + 1))

    return fits(0, 0)


def longest_increasing_path(matrix: list[list[int]]) -> int:
    rows, columns = len(matrix), len(matrix[0])

    @cache
    def longest_from(row: int, column: int) -> int:
        best = 1
        for r, c in ((row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)):
            if 0 <= r < rows and 0 <= c < columns and matrix[r][c] > matrix[row][column]:
                best = max(best, 1 + longest_from(r, c))
        return best

    return max(longest_from(row, column) for row in range(rows) for column in range(columns))


def num_distinct(s: str, t: str) -> int:
    ways = [1] + [0] * len(t)
    for char in s:
        for j in range(len(t), 0, -1):
            if t[j - 1] == char:
                ways[j] += ways[j - 1]
    return ways[-1]
