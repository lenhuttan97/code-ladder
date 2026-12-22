from solutions import is_match, max_coins


def burst_smallest_first(balloons):
    left, coins = list(balloons), 0
    while left:
        i = left.index(min(left))
        before = left[i - 1] if i else 1
        after = left[i + 1] if i + 1 < len(left) else 1
        coins += before * left.pop(i) * after
    return coins


def coins_filled_row_by_row(balloons):
    values = [1, *balloons, 1]
    size = len(values)
    best = [[0] * size for _ in range(size)]
    for left in range(size):
        for right in range(left + 2, size):
            best[left][right] = max(best[left][last] + values[left] * values[last] * values[right] + best[last][right]
                                    for last in range(left + 1, right))
    return best[0][-1]


def star_needs_one(text, pattern):
    if not pattern:
        return not text
    first = bool(text) and pattern[0] in (text[0], ".")
    if pattern[1:2] == "*":
        return first and (star_needs_one(text[1:], pattern) or star_needs_one(text[1:], pattern[2:]))
    return first and star_needs_one(text[1:], pattern[1:])


print("smallest first:", burst_smallest_first([2, 3, 2]), "expected", max_coins([2, 3, 2]))
print("row by row:", coins_filled_row_by_row([3, 1, 5]), "expected", max_coins([3, 1, 5]))
print("star needs one:", star_needs_one("b", "a*b"), "expected", is_match("b", "a*b"))
