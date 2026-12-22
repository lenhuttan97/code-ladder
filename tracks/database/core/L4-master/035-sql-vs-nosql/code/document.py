from collections import Counter

orders = {
    101: {"customer": "Lan", "items": [
        {"product_id": 1, "name": "Tea", "quantity": 2},
        {"product_id": 2, "name": "Coffee", "quantity": 1},
    ]},
    102: {"customer": "Minh", "items": [{"product_id": 1, "name": "Tea", "quantity": 5}]},
}

print("Q1", orders[101])

sold = Counter()
for order in orders.values():
    for item in order["items"]:
        sold[item["name"]] += item["quantity"]
print("Q2", dict(sold), f"({len(orders)} documents read)")

changed = 0
for order in orders.values():
    for item in order["items"]:
        if item["product_id"] == 1:
            item["name"] = "Green tea"
            changed += 1
print("Q3 places changed:", changed)
