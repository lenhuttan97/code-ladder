def final_price(price):
    if price >= 100000:
        return price - price // 10
    return price


assert final_price(99999) == 99999
print(final_price(100000))
