def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart


print("Lan: ", add_item("tea"))
print("Minh:", add_item("milk"))
print("own cart:", add_item("cake", ["tea"]))
