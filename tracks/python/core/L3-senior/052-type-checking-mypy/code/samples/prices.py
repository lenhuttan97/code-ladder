PRICES = {"pen": 5, "book": 30}


def find_price(product):
    return PRICES.get(product)


def total(product: str, quantity: int) -> int:
    return find_price(product) * quantity
