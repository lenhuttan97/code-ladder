from shop.orders import find_discount


def untyped(code):
    return 100 - find_discount(code)


def typed(code: str) -> int:
    return 100 - find_discount(code)
