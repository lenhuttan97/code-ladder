def shipping_fee(weight, express=False):
    fee = 15000
    if weight > 2:
        fee = fee + (weight - 2) * 5000
    if express:
        fee = fee * 2
    return fee


print("1 kg:", shipping_fee(1))
print("4 kg:", shipping_fee(4))
print("4 kg, giao nhanh:", shipping_fee(4, express=True))
