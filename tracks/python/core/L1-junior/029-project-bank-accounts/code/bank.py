class BankError(Exception):
    pass


class InvalidAmountError(BankError):
    pass


class NotEnoughMoneyError(BankError):
    pass


class Account:
    min_balance = 0

    def __init__(self, owner):
        self.owner = owner
        self.history = []
        self._balance = 0

    def balance(self):
        return self._balance

    def deposit(self, amount):
        check_amount(amount)
        self._balance = self._balance + amount
        self.history.append(("gửi", amount))

    def withdraw(self, amount):
        check_amount(amount)
        available = self._balance - self.min_balance
        if amount > available:
            raise NotEnoughMoneyError(f"{self.owner} chỉ rút được {max(available, 0)}")
        self._balance = self._balance - amount
        self.history.append(("rút", amount))


class SavingsAccount(Account):
    min_balance = 50000

    def __init__(self, owner, yearly_percent):
        super().__init__(owner)
        self.yearly_percent = yearly_percent

    def add_monthly_interest(self):
        interest = self._balance * self.yearly_percent // 100 // 12
        if interest > 0:
            self.deposit(interest)


def check_amount(amount):
    if amount <= 0:
        raise InvalidAmountError("số tiền phải lớn hơn 0")


def transfer(source, target, amount):
    source.withdraw(amount)
    target.deposit(amount)
