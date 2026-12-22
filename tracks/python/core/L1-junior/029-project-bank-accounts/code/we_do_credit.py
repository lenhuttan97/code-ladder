from bank import Account, NotEnoughMoneyError


class CreditAccount(Account):
    def __init__(self, owner, limit):
        super().__init__(owner)
        self.min_balance = -limit


hoa = CreditAccount("Hoa", limit=100000)
hoa.withdraw(70000)
print("Số dư:", hoa.balance())
try:
    hoa.withdraw(50000)
except NotEnoughMoneyError as error:
    print("Từ chối:", error)
