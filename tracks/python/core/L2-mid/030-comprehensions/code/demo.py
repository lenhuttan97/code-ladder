orders = [
    {"customer": "Lan", "total": 120, "paid": True},
    {"customer": "Minh", "total": 80, "paid": False},
    {"customer": "Lan", "total": 45, "paid": True},
    {"customer": "Hoa", "total": 200, "paid": True},
]

paid_totals = []
for order in orders:
    if order["paid"]:
        paid_totals.append(order["total"])
print("loop:         ", paid_totals)

print("comprehension:", [order["total"] for order in orders if order["paid"]])
print("set:          ", sorted({order["customer"] for order in orders}))

prices = {"tea": 30, "coffee": 45, "cake": 60}
print("dict:         ", {name: price * 2 for name, price in prices.items() if price < 50})
