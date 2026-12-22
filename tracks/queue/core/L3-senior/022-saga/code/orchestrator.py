"""Orchestration: one coordinator knows the steps and how to undo each of them."""
from services import Delivery, Payment, Refused, Stock


def place_order(order_id, quantity, amount, day, stock, payment, delivery):
    steps = [
        ("stock", lambda: stock.reserve(order_id, quantity), lambda: stock.release(order_id)),
        ("payment", lambda: payment.charge(order_id, amount), lambda: payment.refund(order_id)),
        ("delivery", lambda: delivery.book(order_id, day), lambda: delivery.cancel(order_id)),
    ]
    log, undo = [], []
    for name, action, compensate in steps:
        try:
            action()
        except Refused as reason:
            log.append(f"{name} refused: {reason}")
            for done, compensate_done in reversed(undo):
                compensate_done()
                log.append(f"undo {done}")
            return False, log
        log.append(f"{name} ok")
        undo.append((name, compensate))
    return True, log


if __name__ == "__main__":
    stock, payment, delivery = Stock(10), Payment(100), Delivery()
    for order_id, day in ((1, "mon"), (2, "sun")):
        ok, log = place_order(order_id, 3, 40, day, stock, payment, delivery)
        print("order", order_id, "confirmed" if ok else "cancelled", log)
    print("stock:", stock.quantity, "| balance:", payment.balance)
