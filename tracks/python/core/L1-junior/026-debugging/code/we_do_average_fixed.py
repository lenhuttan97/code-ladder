def average_price(items):
    total = 0
    count = 0
    for item in items:
        total = total + item["price"] * item["qty"]
        count = count + item["qty"]
    return total / count


items = [
    {"name": "bút", "price": 5000, "qty": 2},
    {"name": "vở", "price": 12000, "qty": 3},
]
assert average_price(items) == 9200
print(average_price(items))
