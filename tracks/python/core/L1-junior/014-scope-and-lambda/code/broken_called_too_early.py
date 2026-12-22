def add_fee(price):
    return price + 2000


def apply_to_all(prices, change):
    result = []
    for price in prices:
        result.append(change(price))
    return result


print(apply_to_all([50000, 80000], add_fee(50000)))
