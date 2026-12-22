from durable import Crash, run_saga
from services import Delivery, Payment, Stock

stock, payment, delivery, saved = Stock(10), Payment(100), Delivery(), []
steps = [
    ("stock", lambda: stock.reserve(1, 3)),
    ("payment", lambda: payment.charge(1, 40)),
    ("delivery", lambda: delivery.book(1, "mon")),
]
try:
    run_saga(steps, saved, crash_after="payment")
except Crash:
    print("crashed, saved steps:", saved, "| balance:", payment.balance)
run_saga(steps, saved)
print("after restart:", saved, "| balance:", payment.balance)
