from concurrent.futures import ThreadPoolExecutor


def save(n):
    return 10 // n


with ThreadPoolExecutor() as pool:
    future = pool.submit(save, 0)
print("finished, nobody noticed:", future.done())
print("the error was here:", repr(future.exception()))
