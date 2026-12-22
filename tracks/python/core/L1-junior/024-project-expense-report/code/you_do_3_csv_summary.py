import csv
from pathlib import Path

from expenses import load_expenses, total_by_month

expenses, problems = load_expenses("expenses.csv")
with open("summary.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["month", "total"])
    writer.writeheader()
    for month, categories in total_by_month(expenses).items():
        writer.writerow({"month": month, "total": sum(categories.values())})
print(Path("summary.csv").read_text(encoding="utf-8").strip())
