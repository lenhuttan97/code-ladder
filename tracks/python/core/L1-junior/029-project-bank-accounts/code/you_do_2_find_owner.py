from bank import Account, BankError


class Bank:
    def __init__(self):
        self.accounts = {}

    def open(self, owner):
        if owner in self.accounts:
            raise BankError(f"{owner} đã có tài khoản")
        self.accounts[owner] = Account(owner)
        return self.accounts[owner]

    def find(self, owner):
        if owner not in self.accounts:
            raise BankError(f"không có tài khoản của {owner}")
        return self.accounts[owner]


bank = Bank()
bank.open("Lan")
for action, owner in [(bank.open, "Lan"), (bank.find, "Hoa")]:
    try:
        action(owner)
    except BankError as error:
        print("Lỗi:", error)
