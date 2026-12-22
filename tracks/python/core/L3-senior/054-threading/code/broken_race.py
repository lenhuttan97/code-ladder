import threading
import time

stock = 10


def buy(quantity):
    global stock
    left = stock
    time.sleep(0.05)
    stock = left - quantity


threads = [threading.Thread(target=buy, args=(1,)) for _ in range(5)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
print("stock:", stock, "expected 5")
