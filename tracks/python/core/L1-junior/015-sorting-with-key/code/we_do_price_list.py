prices = {"sữa": 32000, "trà": 15000, "bánh": 15000, "cà phê": 45000}

menu = sorted(prices.items(), key=lambda item: (item[1], item[0]))
for name, price in menu:
    print(f"{name}: {price}")

most_expensive = menu[-1]
print("Đắt nhất:", most_expensive[0])
