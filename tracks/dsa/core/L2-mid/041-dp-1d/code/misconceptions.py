from solutions import coin_change, max_product


def coin_change_greedy(coins, amount):
    used = 0
    for coin in sorted(coins, reverse=True):
        used += amount // coin
        amount %= coin
    return used if amount == 0 else -1


def max_product_highest_only(nums):
    best = highest = nums[0]
    for value in nums[1:]:
        highest = max(value, highest * value)
        best = max(best, highest)
    return best


calls = 0


def rob_slow(money, i=0):
    global calls
    calls += 1
    if i >= len(money):
        return 0
    return max(rob_slow(money, i + 1), money[i] + rob_slow(money, i + 2))


print("greedy coins:", coin_change_greedy([1, 3, 4], 6), "| dp:", coin_change([1, 3, 4], 6))
print("highest only:", max_product_highest_only([-2, 3, -4]), "| both:", max_product([-2, 3, -4]))
rob_slow([1] * 25)
print("25 houses without a table:", calls, "calls")
