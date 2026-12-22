def min_path_sum(grid):
    """Completion problem (LeetCode 64) with a single row."""
    row = [0] + [float("inf")] * (len(grid[0]) - 1)
    for line in grid:
        row[0] += line[0]
        for column in range(1, len(line)):
            row[column] = min(row[column], row[column - 1]) + line[column]
    return row[-1]


def rob(houses):
    """Exercise 1 (LeetCode 198): two numbers are the whole state."""
    skipped = taken = 0
    for money in houses:
        skipped, taken = max(skipped, taken), skipped + money
    return max(skipped, taken)


def best_time_with_cooldown(prices):
    """Exercise 2 (LeetCode 309): replace `day of last sale` by three named states."""
    holding, sold, resting = float("-inf"), 0, 0
    for price in prices:
        holding, sold, resting = max(holding, resting - price), holding + price, max(resting, sold)
    return max(sold, resting)
