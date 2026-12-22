def climb(n):
    ways = [1] * n
    for i in range(2, n + 1):
        ways[i] = ways[i - 1] + ways[i - 2]
    return ways[n]


climb(5)
