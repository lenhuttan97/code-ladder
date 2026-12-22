"""Solutions for the exercises."""


class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def __repr__(self):
        return f"Temperature({self.celsius})"

    def __eq__(self, other):
        return self.celsius == other.celsius if isinstance(other, Temperature) else NotImplemented

    def __lt__(self, other):
        return self.celsius < other.celsius if isinstance(other, Temperature) else NotImplemented


class Cart:
    def __init__(self):
        self._quantities = {}

    def __setitem__(self, product, quantity):
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        self._quantities[product] = quantity

    def __getitem__(self, product):
        return self._quantities.get(product, 0)

    def __delitem__(self, product):
        del self._quantities[product]

    def __iter__(self):
        return iter(self._quantities)

    def __len__(self):
        return len(self._quantities)


class Multiplier:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, value):
        return value * self.factor
