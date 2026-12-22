"""Choreography: nobody is in charge, every service reacts to events."""
from collections import defaultdict, deque

from services import Payment, Refused, Stock


def run(first_event, handlers):
    queue, history = deque([first_event]), []
    while queue:
        name, order = queue.popleft()
        history.append(name)
        for handler in handlers[name]:
            queue.extend((event, order) for event in handler(order))
    return history


def build(stock, payment):
    handlers = defaultdict(list)

    def reserve(order):
        try:
            stock.reserve(order["id"], order["quantity"])
            return ["StockReserved"]
        except Refused:
            return ["StockRefused"]

    def charge(order):
        try:
            payment.charge(order["id"], order["amount"])
            return ["PaymentTaken"]
        except Refused:
            return ["PaymentRefused"]

    def release(order):
        stock.release(order["id"])
        return ["StockReleased"]

    handlers["OrderPlaced"].append(reserve)
    handlers["StockReserved"].append(charge)
    handlers["PaymentTaken"].append(lambda order: ["OrderConfirmed"])
    handlers["PaymentRefused"].append(release)
    handlers["StockReleased"].append(lambda order: ["OrderCancelled"])
    handlers["StockRefused"].append(lambda order: ["OrderCancelled"])
    return handlers


if __name__ == "__main__":
    stock = Stock(10)
    handlers = build(stock, Payment(50))
    for order_id in (1, 2):
        print(run(("OrderPlaced", {"id": order_id, "quantity": 3, "amount": 40}), handlers))
    print("stock:", stock.quantity)
