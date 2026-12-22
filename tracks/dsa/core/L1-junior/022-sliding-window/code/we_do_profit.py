def max_profit(prices):
    lowest = float("inf")
    best = 0
    for price in prices:
        best = max(best, price - lowest)
        lowest = min(lowest, price)
    return best


if __name__ == "__main__":
    print(max_profit([7, 1, 5, 3, 6, 4]), max_profit([7, 6, 4]))
