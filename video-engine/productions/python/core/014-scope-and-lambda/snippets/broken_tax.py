def make_tax(percent):
    def tax(price):
        return price * percent // 100
    return tax()

make_tax(5)
