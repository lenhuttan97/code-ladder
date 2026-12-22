def fewest_coins(coins, amount):
    # fewest[i]: smallest number of coins that pays exactly i
    fewest = [0] + [float("inf")] * amount
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                fewest[i] = min(fewest[i], fewest[i - coin] + 1)
    return fewest[amount] if fewest[amount] < float("inf") else -1


if __name__ == "__main__":
    print(fewest_coins([1, 3, 4], 6))
    print(fewest_coins([5], 3))
