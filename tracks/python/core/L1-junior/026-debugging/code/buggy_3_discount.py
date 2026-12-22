def final_price(price):
    if price > 100000:
        return price - price // 10
    return price


print(final_price(100000))
