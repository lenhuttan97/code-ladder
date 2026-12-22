def climb_three(n):
    # ways[i]: number of ways to reach step i
    ways = [1] * (n + 1)
    for i in range(2, n + 1):
        ways[i] = sum(ways[max(0, i - 3) : i])
    return ways[n]


if __name__ == "__main__":
    print(climb_three(4))
