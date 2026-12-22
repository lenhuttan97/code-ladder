from we_do_lower_bound import lower_bound


def count(items, target):
    return lower_bound(items, target + 1) - lower_bound(items, target)


print(count([1, 3, 3, 3, 7], 3))
print(count([1, 3, 3, 3, 7], 4))
