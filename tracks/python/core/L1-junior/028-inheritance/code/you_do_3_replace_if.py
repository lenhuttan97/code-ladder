class AdultTicket:
    def price(self):
        return 50000


class ChildTicket:
    def price(self):
        return 25000


class FreeTicket:
    def price(self):
        return 0


for ticket in [AdultTicket(), ChildTicket(), FreeTicket()]:
    print(ticket.price())
