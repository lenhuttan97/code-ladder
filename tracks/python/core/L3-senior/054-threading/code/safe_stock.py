import threading

from stock import Stock

stock = Stock(10)
answers = []
threads = [threading.Thread(target=lambda: answers.append(stock.buy(3))) for _ in range(5)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
print("sold:", answers.count(True), "refused:", answers.count(False), "left:", stock.quantity)
