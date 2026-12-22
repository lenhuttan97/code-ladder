from expenses import load_expenses


def total_by_category(expenses):
    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]
    return totals


expenses, problems = load_expenses("expenses.csv")
print(total_by_category(expenses))
