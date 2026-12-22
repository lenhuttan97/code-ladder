calls = 0


def climb_recursive(n):
    global calls
    calls += 1
    if n <= 1:
        return 1
    return climb_recursive(n - 1) + climb_recursive(n - 2)


def climb_memo(n, known=None):
    global calls
    calls += 1
    if known is None:
        known = {}
    if n <= 1:
        return 1
    if n not in known:
        known[n] = climb_memo(n - 1, known) + climb_memo(n - 2, known)
    return known[n]


def climb_table(n):
    ways = [1] * (n + 1)
    for i in range(2, n + 1):
        ways[i] = ways[i - 1] + ways[i - 2]
    return ways[n]


def climb_two_variables(n):
    previous, current = 1, 1
    for _ in range(2, n + 1):
        previous, current = current, previous + current
    return current


if __name__ == "__main__":
    for climb in (climb_recursive, climb_memo):
        calls = 0
        print(climb.__name__, climb(20), "số lời gọi:", calls)
    print(climb_table(20), climb_two_variables(20))
