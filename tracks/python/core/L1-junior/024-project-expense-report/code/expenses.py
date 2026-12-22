import csv
from datetime import date


def load_expenses(path):
    expenses = []
    problems = []
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                expense = {
                    "date": date.fromisoformat(row["date"]),
                    "category": row["category"],
                    "amount": int(row["amount"]),
                }
            except ValueError as error:
                problems.append(f"dòng {reader.line_num}: {error}")
            else:
                expenses.append(expense)
    return expenses, problems


def total_by_month(expenses):
    totals = {}
    for expense in expenses:
        month = expense["date"].strftime("%Y-%m")
        if month not in totals:
            totals[month] = {}
        categories = totals[month]
        category = expense["category"]
        categories[category] = categories.get(category, 0) + expense["amount"]
    return totals
