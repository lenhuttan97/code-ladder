def is_idempotent(make, action):
    once, twice = make(), make()
    action(once)
    action(twice)
    action(twice)
    return once == twice


def set_price(product):
    product["price"] = 5000


def raise_price(product):
    product["price"] += 1000


print(
    is_idempotent(lambda: {"price": 1}, set_price),
    is_idempotent(lambda: {"price": 1}, raise_price),
    is_idempotent(set, lambda s: s.add("a")),
    is_idempotent(list, lambda l: l.append("a")),
)
