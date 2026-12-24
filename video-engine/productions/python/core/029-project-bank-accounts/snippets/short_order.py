from bank import Account, BankError
lan, minh = Account("Lan"), Account("Minh")
try:
    minh.deposit(100000)
    lan.withdraw(100000)
except BankError as error:
    print("Từ chối:", error)
print("Minh:", minh.balance())
