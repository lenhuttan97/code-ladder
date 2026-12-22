def add_item(item, cart=[]):
    cart.append(item)
    return cart


lan = add_item("tea")
minh = add_item("milk")
print("Lan: ", lan)
print("Minh:", minh)
print("same list:", lan is minh)
print("stored in the function:", add_item.__defaults__)
