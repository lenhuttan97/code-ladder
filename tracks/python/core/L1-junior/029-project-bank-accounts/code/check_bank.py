from bank import Account, BankError, SavingsAccount, transfer

lan = Account("Lan")
minh = SavingsAccount("Minh", yearly_percent=6)
lan.deposit(300000)
transfer(lan, minh, 200000)
minh.add_monthly_interest()
print("Lan:", lan.balance())
print("Minh:", minh.balance())

for source, target, amount in [(lan, minh, 500000), (minh, lan, 180000), (lan, minh, -1)]:
    try:
        transfer(source, target, amount)
    except BankError as error:
        print("Từ chối:", error)

assert lan.balance() + minh.balance() == 301000
print("Lịch sử của Minh:", minh.history)
