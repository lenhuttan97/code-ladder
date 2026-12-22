from solutions import change, min_distance, num_distinct


def change_counting_orders(amount, coins):
    ways = [1] + [0] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                ways[total] += ways[total - coin]
    return ways[amount]


def distinct_left_to_right(s, t):
    ways = [1] + [0] * len(t)
    for char in s:
        for j in range(1, len(t) + 1):
            if t[j - 1] == char:
                ways[j] += ways[j - 1]
    return ways[-1]


def distance_with_zero_border(a, b):
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            same = a[i - 1] == b[j - 1]
            table[i][j] = table[i - 1][j - 1] if same else 1 + min(
                table[i - 1][j], table[i][j - 1], table[i - 1][j - 1])
    return table[-1][-1]


rows = [[0] * 3] * 2
rows[0][0] = 7
print("shared rows:", rows)
print("amount outside, coins inside:", change_counting_orders(3, [1, 2]), "expected", change(3, [1, 2]))
print("left to right:", distinct_left_to_right("a", "aa"), "expected", num_distinct("a", "aa"))
print("zero border:", distance_with_zero_border("abc", "c"), "expected", min_distance("abc", "c"))
