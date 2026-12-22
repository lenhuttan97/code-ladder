from functools import cache

calls = 0


@cache
def price_on(day):
    global calls
    calls += 1
    return PRICES[day]


PRICES = {"mon": 10}
print(price_on("mon"))
PRICES["mon"] = 12
print(price_on("mon"), "but the price is", PRICES["mon"])
