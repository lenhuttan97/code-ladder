drinks = ["trà", "cà phê"]
prices = [25000, 35000]  # thứ tự trả lời: cà phê trước, trà sau

for drink, price in zip(drinks, prices):
    print(drink, price)
