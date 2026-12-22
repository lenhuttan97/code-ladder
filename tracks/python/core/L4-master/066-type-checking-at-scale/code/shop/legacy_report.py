from shop.orders import find_discount


def describe(code: str) -> str:
    return "discount " + find_discount(code)
