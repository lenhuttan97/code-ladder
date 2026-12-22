def total(items):
    result = 0
    for item in items:
        result = result + int(item["price"] * item["qty"])
    return result


print(total([{"price": 12, "qty": "3"}]))
