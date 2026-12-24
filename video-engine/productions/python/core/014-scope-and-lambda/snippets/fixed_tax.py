def make_tax(percent):
    def tax(price):
        return price * percent // 100
    return tax

print(make_tax(5)(100000))
