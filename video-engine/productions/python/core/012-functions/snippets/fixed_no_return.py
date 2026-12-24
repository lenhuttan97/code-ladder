def add_tax(price):
    return price + price // 10


total = add_tax(50000) + 1000
print(total)
