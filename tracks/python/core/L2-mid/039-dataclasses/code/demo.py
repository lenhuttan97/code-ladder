from dataclasses import asdict, dataclass, field, replace


class ProductByHand:
    def __init__(self, name, price, tags=None):
        self.name = name
        self.price = price
        self.tags = tags if tags is not None else []

    def __repr__(self):
        return f"ProductByHand(name={self.name!r}, price={self.price!r}, tags={self.tags!r})"

    def __eq__(self, other):
        if not isinstance(other, ProductByHand):
            return NotImplemented
        return (self.name, self.price, self.tags) == (other.name, other.price, other.tags)


@dataclass
class Product:
    name: str
    price: int
    tags: list[str] = field(default_factory=list)


print(ProductByHand("Vở", 10_000))
notebook = Product("Vở", 10_000)
print(notebook)
print("equal:", notebook == Product("Vở", 10_000))
print("copy with a change:", replace(notebook, price=12_000))
print("as dict:", asdict(notebook))
