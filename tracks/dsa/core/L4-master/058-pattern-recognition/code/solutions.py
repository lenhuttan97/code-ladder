import heapq
from collections import deque


def subarray_sum(numbers, target):
    seen, prefix, found = {0: 1}, 0, 0
    for number in numbers:
        prefix += number
        found += seen.get(prefix - target, 0)
        seen[prefix] = seen.get(prefix, 0) + 1
    return found


def ship_within_days(weights, days):
    def days_needed(capacity):
        used, load = 1, 0
        for weight in weights:
            if load + weight > capacity:
                used, load = used + 1, 0
            load += weight
        return used

    low, high = max(weights), sum(weights)
    while low < high:
        middle = (low + high) // 2
        if days_needed(middle) <= days:
            high = middle
        else:
            low = middle + 1
    return low


def oranges_rotting(grid):
    rows, columns = len(grid), len(grid[0])
    rotten = {(r, c) for r in range(rows) for c in range(columns) if grid[r][c] == 2}
    fresh = {(r, c) for r in range(rows) for c in range(columns) if grid[r][c] == 1}
    queue, minutes = deque((cell, 0) for cell in rotten), 0
    while queue:
        (r, c), minutes = queue.popleft()
        for near in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if near in fresh:
                fresh.remove(near)
                queue.append((near, minutes + 1))
    return -1 if fresh else minutes


def k_closest(points, k):
    kept = []
    for x, y in points:
        heapq.heappush(kept, (-(x * x + y * y), x, y))
        if len(kept) > k:
            heapq.heappop(kept)
    return [[x, y] for _, x, y in kept]


def partition_labels(text):
    last = {letter: index for index, letter in enumerate(text)}
    sizes, start, end = [], 0, 0
    for index, letter in enumerate(text):
        end = max(end, last[letter])
        if index == end:
            sizes.append(end - start + 1)
            start = index + 1
    return sizes


def coin_change(coins, amount):
    fewest = [0] + [amount + 1] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                fewest[total] = min(fewest[total], fewest[total - coin] + 1)
    return fewest[amount] if fewest[amount] <= amount else -1
