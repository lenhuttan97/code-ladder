from services import Delivery, Payment, Refused, Stock

stock, payment, delivery = Stock(10), Payment(100), Delivery()
try:
    stock.reserve(1, 3)
    payment.charge(1, 40)
    delivery.book(1, "sun")
except Refused as reason:
    print("order failed:", reason)
print("stock:", stock.quantity, "| balance:", payment.balance, "| deliveries:", len(delivery.booked))
