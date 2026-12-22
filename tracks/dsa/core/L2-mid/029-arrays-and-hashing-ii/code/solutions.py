from collections import Counter, defaultdict


def group_anagrams(words: list[str]) -> list[list[str]]:
    groups: defaultdict[str, list[str]] = defaultdict(list)
    for word in words:
        groups["".join(sorted(word))].append(word)
    return list(groups.values())


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
    for value, count in Counter(nums).items():
        buckets[count].append(value)
    result: list[int] = []
    for bucket in reversed(buckets):
        result.extend(bucket)
    return result[:k]


def product_except_self(nums: list[int]) -> list[int]:
    result = [1] * len(nums)
    prefix = 1
    for i in range(len(nums)):
        result[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(len(nums) - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]
    return result


def is_valid_sudoku(board: list[list[str]]) -> bool:
    seen: set[tuple] = set()
    for row in range(9):
        for col in range(9):
            digit = board[row][col]
            if digit == ".":
                continue
            keys = {("row", row, digit), ("col", col, digit), ("box", row // 3, col // 3, digit)}
            if seen & keys:
                return False
            seen |= keys
    return True


def encode(words: list[str]) -> str:
    return "".join(f"{len(word)}#{word}" for word in words)


def decode(text: str) -> list[str]:
    words = []
    i = 0
    while i < len(text):
        separator = text.index("#", i)
        start = separator + 1
        end = start + int(text[i:separator])
        words.append(text[start:end])
        i = end
    return words


def longest_consecutive(nums: list[int]) -> int:
    values = set(nums)
    best = 0
    for value in values:
        if value - 1 in values:
            continue
        end = value
        while end + 1 in values:
            end += 1
        best = max(best, end - value + 1)
    return best
