from bisect import bisect_left


def rob(money: list[int]) -> int:
    before_previous = previous = 0
    for amount in money:
        before_previous, previous = previous, max(previous, before_previous + amount)
    return previous


def rob_circle(money: list[int]) -> int:
    if len(money) == 1:
        return money[0]
    return max(rob(money[1:]), rob(money[:-1]))


def coin_change(coins: list[int], amount: int) -> int:
    unreachable = amount + 1
    fewest = [0] + [unreachable] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                fewest[total] = min(fewest[total], fewest[total - coin] + 1)
    return fewest[amount] if fewest[amount] != unreachable else -1


def word_break(s: str, words: list[str]) -> bool:
    vocabulary = set(words)
    longest = max(map(len, vocabulary), default=0)
    reachable = [True] + [False] * len(s)
    for end in range(1, len(s) + 1):
        reachable[end] = any(
            reachable[start] and s[start:end] in vocabulary for start in range(max(0, end - longest), end)
        )
    return reachable[len(s)]


def num_decodings(s: str) -> int:
    before_previous, previous = 0, 1
    for i, digit in enumerate(s):
        current = previous if digit != "0" else 0
        if i > 0 and 10 <= int(s[i - 1:i + 1]) <= 26:
            current += before_previous
        before_previous, previous = previous, current
    return previous


def length_of_lis(nums: list[int]) -> int:
    smallest_tail: list[int] = []
    for value in nums:
        i = bisect_left(smallest_tail, value)
        if i == len(smallest_tail):
            smallest_tail.append(value)
        else:
            smallest_tail[i] = value
    return len(smallest_tail)


def max_product(nums: list[int]) -> int:
    best = highest = lowest = nums[0]
    for value in nums[1:]:
        options = (value, highest * value, lowest * value)
        highest, lowest = max(options), min(options)
        best = max(best, highest)
    return best


def can_partition(nums: list[int]) -> bool:
    total = sum(nums)
    if total % 2:
        return False
    sums = {0}
    for value in nums:
        sums |= {s + value for s in sums if s + value <= total // 2}
    return total // 2 in sums


def palindromes(s: str) -> list[str]:
    """Every palindromic substring, found by growing around each centre."""
    found = []
    for centre in range(2 * len(s) - 1):
        left, right = centre // 2, (centre + 1) // 2
        while left >= 0 and right < len(s) and s[left] == s[right]:
            found.append(s[left:right + 1])
            left -= 1
            right += 1
    return found


def count_palindromes(s: str) -> int:
    return len(palindromes(s))


def longest_palindrome(s: str) -> str:
    return max(palindromes(s), key=len, default="")
