PRICES = {"pen": 5, "book": 30}


def find_price(product: str) -> int | None:
    return PRICES.get(product)


def total(product: str, quantity: int) -> int:
    price = find_price(product)
    if price is None:
        raise KeyError(product)
    return price * quantity
