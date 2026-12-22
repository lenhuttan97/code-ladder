def apply(order, message):
    if message["version"] <= order["version"]:
        return False
    order["status"] = message["status"]
    order["version"] = message["version"]
    return True


order = {"status": "new", "version": 0}
paid = {"status": "paid", "version": 1}
shipped = {"status": "shipped", "version": 2}
for message in [paid, shipped, paid]:
    print(message["status"], apply(order, message), "->", order["status"])
