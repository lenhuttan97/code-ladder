from bank import Account, BankError


def bad_transfer(source, target, amount):
    target.deposit(amount)
    source.withdraw(amount)


lan = Account("Lan")
minh = Account("Minh")
try:
    bad_transfer(lan, minh, 100000)
except BankError as error:
    print("Từ chối:", error)
print("Minh:", minh.balance())
