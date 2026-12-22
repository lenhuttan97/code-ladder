def line_total(item):
    return item["price"] * item["qty"]


def invoice_total(items):
    total = 0
    for item in items:
        total = total + line_total(item)
    return total


items = [
    {"name": "bút", "price": 5000, "qty": 2},
    {"name": "vở", "price": 12000, "qty": "3"},
]
print(invoice_total(items))
