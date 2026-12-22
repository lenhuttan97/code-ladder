from bank import Account


def statement(account):
    lines = []
    for action, amount in account.history:
        lines.append(f"{action} {amount}")
    lines.append(f"số dư {account.balance()}")
    return lines


lan = Account("Lan")
lan.deposit(300000)
lan.withdraw(200000)
for line in statement(lan):
    print(line)
