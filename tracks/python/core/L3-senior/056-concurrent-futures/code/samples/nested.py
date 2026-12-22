from concurrent.futures import ThreadPoolExecutor

pool = ThreadPoolExecutor(max_workers=1)


def outer():
    return pool.submit(lambda: "inner").result()


print(pool.submit(outer).result())
