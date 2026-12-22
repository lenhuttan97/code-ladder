from tiny_vm import run


def total(price, count):
    return price * count + 5


def sum_to(n):
    result = 0
    while n > 0:
        result += n
        n -= 1
    return result


print("result:", run(total, 10, 3, trace=True))
print("sum_to(100):", run(sum_to, 100), "real:", sum_to(100))
