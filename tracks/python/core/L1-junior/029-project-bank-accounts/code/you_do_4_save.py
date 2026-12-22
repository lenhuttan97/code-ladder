import json

from bank import Account


def save_accounts(path, accounts):
    balances = {}
    for account in accounts:
        balances[account.owner] = account.balance()
    with open(path, "w", encoding="utf-8") as file:
        json.dump(balances, file, ensure_ascii=False)


def load_accounts(path):
    accounts = []
    with open(path, encoding="utf-8") as file:
        for owner, balance in json.load(file).items():
            account = Account(owner)
            if balance > 0:
                account.deposit(balance)
            accounts.append(account)
    return accounts


lan = Account("Lan")
lan.deposit(120000)
minh = Account("Minh")
minh.deposit(80000)
save_accounts("bank.json", [lan, minh])
for account in load_accounts("bank.json"):
    print(account.owner, account.balance())
