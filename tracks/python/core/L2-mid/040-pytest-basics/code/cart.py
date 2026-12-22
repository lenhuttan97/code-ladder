# module: code under test
class Cart:
    def __init__(self):
        self._prices = {}

    def add(self, name, price):
        if price <= 0:
            raise ValueError(f"price must be positive, got {price}")
        self._prices[name] = price

    @property
    def total(self):
        return sum(self._prices.values())

    def discounted(self, percent):
        return self.total * (100 - percent) / 100
