def apply_to_all(prices, change):
    result = []
    for price in prices:
        result.append(change(price))
    return result


def make_discount(percent):
    def discount(price):
        return price * (100 - percent) // 100

    return discount


prices = [50000, 120000, 80000]
student = make_discount(20)

print("Sinh viên:", apply_to_all(prices, student))
print("Thành viên:", apply_to_all(prices, make_discount(5)))
print("Gói quà:", apply_to_all(prices, lambda price: price + 2000))
print("Giá gốc:", prices)
