orders = ["phở", "bún", "phở", "cơm", "phở", "bún"]
prices = {"phở": 45000, "bún": 40000, "cơm": 35000}

counts = {}
for dish in orders:
    counts[dish] = counts.get(dish, 0) + 1

total = 0
for dish, quantity in counts.items():
    cost = prices[dish] * quantity
    total = total + cost
    print(f"{dish}: {quantity} x {prices[dish]} = {cost}")

print("Tổng:", total)
print("Số món khác nhau:", len(set(orders)))
