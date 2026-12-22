stock = {"bút": 10, "vở": 5}
stock["bút"] = stock["bút"] - 3
stock["tẩy"] = 20
del stock["vở"]
print(stock)
print(stock.get("thước", 0))
