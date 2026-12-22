import math

TAX_PERCENT = 8


def add_tax(price):
    return price + price * TAX_PERCENT // 100


def boxes_needed(items, box_size):
    return math.ceil(items / box_size)


if __name__ == "__main__":
    print("Thử add_tax:", add_tax(100000))
    print("Thử boxes_needed:", boxes_needed(13, 6))
