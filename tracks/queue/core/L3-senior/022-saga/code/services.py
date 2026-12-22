"""Three services. Each one owns its data; there is no shared transaction."""


class Refused(Exception):
    """A business refusal: trying again will not help."""


class Stock:
    def __init__(self, quantity):
        self.quantity = quantity
        self.reserved = {}

    def reserve(self, order_id, quantity):
        if order_id in self.reserved:
            return
        if quantity > self.quantity:
            raise Refused("not enough stock")
        self.quantity -= quantity
        self.reserved[order_id] = quantity

    def release(self, order_id):
        self.quantity += self.reserved.pop(order_id, 0)


class Payment:
    def __init__(self, balance):
        self.balance = balance
        self.charged = {}

    def charge(self, order_id, amount):
        if order_id in self.charged:
            return
        if amount > self.balance:
            raise Refused("card declined")
        self.balance -= amount
        self.charged[order_id] = amount

    def refund(self, order_id):
        self.balance += self.charged.pop(order_id, 0)


class Delivery:
    def __init__(self, open_days=("mon",)):
        self.open_days = open_days
        self.booked = {}

    def book(self, order_id, day):
        if day not in self.open_days:
            raise Refused("no truck on " + day)
        self.booked[order_id] = day

    def cancel(self, order_id):
        self.booked.pop(order_id, None)
