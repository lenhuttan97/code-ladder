PRICES = {"pen": 5, "book": 30}


def find_price(product: str) -> int | None:
    return PRICES.get(product)


def total(product: str, quantity: int) -> int:
    return find_price(product) * quantity
