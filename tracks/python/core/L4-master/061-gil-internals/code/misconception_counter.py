import threading


class Stock:
    def __init__(self):
        self.left = 1
        self.sold = 0


def sell(stock, both_checked):
    if stock.left > 0:
        both_checked.wait()
        stock.left -= 1
        stock.sold += 1


def sell_safely(stock, lock):
    with lock:
        if stock.left > 0:
            stock.left -= 1
            stock.sold += 1


def run(target, stock, helper):
    threads = [threading.Thread(target=target, args=(stock, helper)) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return stock


unsafe = run(sell, Stock(), threading.Barrier(2))
print("without a lock: sold", unsafe.sold, "of 1, left", unsafe.left)
safe = run(sell_safely, Stock(), threading.Lock())
print("with a lock:    sold", safe.sold, "of 1, left", safe.left)
