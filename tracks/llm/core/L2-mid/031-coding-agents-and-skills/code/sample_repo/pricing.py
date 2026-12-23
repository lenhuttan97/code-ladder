"""Order totals. Rule: from 10 items of the same kind, 10% off."""


def line_total(price, quantity):
    total = price * quantity
    if quantity > 10:
        total = total * 90 // 100
    return total
