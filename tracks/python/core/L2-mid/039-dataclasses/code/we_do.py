from dataclasses import dataclass, field


@dataclass
class Order:
    customer: str
    quantities: dict[str, int] = field(default_factory=dict)
    note: str = field(default="", compare=False)

    def add(self, product, quantity=1):
        self.quantities[product] = self.quantities.get(product, 0) + quantity


first, second = Order("Lan"), Order("Lan", note="giao buổi sáng")
print("equal while empty:", first == second)
first.add("tea", 2)
print(first)
print(second)
