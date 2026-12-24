def ticket_price(age, base=80000):
    if age < 6:
        return 0
    return base


print(ticket_price(30))
