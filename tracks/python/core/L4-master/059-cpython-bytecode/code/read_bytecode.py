import dis


def total(price, count):
    return price * count + 5


dis.dis(total)
print("constants:", total.__code__.co_consts)
print("locals:   ", total.__code__.co_varnames)
print("stack size:", total.__code__.co_stacksize)
