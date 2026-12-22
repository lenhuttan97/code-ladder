from bank import Account

lan = Account("Lan")
lan._balance = lan._balance - 500000
print(lan.balance(), lan.history)
