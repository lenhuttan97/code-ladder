# module: code under test
import json
from pathlib import Path


class AccountStore:
    def __init__(self, path):
        self._path = Path(path)

    def balances(self):
        return json.loads(self._path.read_text()) if self._path.exists() else {}

    def deposit(self, name, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        balances = self.balances()
        balances[name] = balances.get(name, 0) + amount
        self._path.write_text(json.dumps(balances))


def grade(score):
    if not 0 <= score <= 10:
        raise ValueError(f"score out of range: {score}")
    if score >= 8:
        return "giỏi"
    return "đạt" if score >= 5 else "chưa đạt"
