def average_price(items):
    total = 0
    for item in items:
        total = total + item["price"] * item["qty"]
    breakpoint()
    return total / len(items)


items = [
    {"name": "bút", "price": 5000, "qty": 2},
    {"name": "vở", "price": 12000, "qty": 3},
]
print(average_price(items))
