class Cart:
    def __init__(self):
        self.lines = []

    def add(self, name, price, quantity):
        self.lines.append((name, price, quantity))

    def total(self):
        result = 0
        for name, price, quantity in self.lines:
            result = result + price * quantity
        return result

    def __str__(self):
        return f"{len(self.lines)} món, {self.total()} đồng"


cart = Cart()
cart.add("bút", 5000, 2)
cart.add("vở", 12000, 3)
print(cart)
