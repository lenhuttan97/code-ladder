def add_fee(price):
    return price + 2000
def apply(price, change):
    return change(price)
print(apply(50000, add_fee(50000)))
