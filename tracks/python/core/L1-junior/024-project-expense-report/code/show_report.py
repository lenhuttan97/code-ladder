from pathlib import Path

from report import main

main("expenses.csv", "report.json")
print(Path("report.json").read_text(encoding="utf-8"))
