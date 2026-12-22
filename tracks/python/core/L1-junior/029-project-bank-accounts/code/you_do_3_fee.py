from bank import Account, BankError


class FeeAccount(Account):
    fee = 1000

    def withdraw(self, amount):
        super().withdraw(amount + self.fee)


lan = FeeAccount("Lan")
lan.deposit(50000)
lan.withdraw(20000)
print(lan.balance())
try:
    lan.withdraw(29000)
except BankError as error:
    print("Từ chối:", error)
assert lan.balance() == 29000
