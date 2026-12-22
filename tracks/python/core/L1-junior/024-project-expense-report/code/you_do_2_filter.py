from datetime import date

from expenses import load_expenses


def expenses_between(expenses, start, end):
    selected = []
    for expense in expenses:
        if start <= expense["date"] <= end:
            selected.append(expense)
    return selected


expenses, problems = load_expenses("expenses.csv")
print(len(expenses_between(expenses, date(2026, 1, 10), date(2026, 2, 2))))
