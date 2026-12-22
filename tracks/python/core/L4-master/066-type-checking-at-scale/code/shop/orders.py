from shop.money import Money


def find_discount(code: str) -> int | None:
    return {"TET": 20, "NEW": 10}.get(code)


def total(prices: list[Money], code: str) -> Money:
    result = Money(0)
    for price in prices:
        result = result + price
    discount = find_discount(code) or 0
    return Money(result.amount * (100 - discount) // 100)


def print_total(prices, code):
    print(total(prices, code).amount)
