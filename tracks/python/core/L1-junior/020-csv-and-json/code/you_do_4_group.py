import csv
import json
from pathlib import Path

Path("sales.csv").write_text("city,amount\nHuế,100\nVinh,50\nHuế,30\n", encoding="utf-8")

totals = {}
with open("sales.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        totals[row["city"]] = totals.get(row["city"], 0) + int(row["amount"])
print(json.dumps(totals, ensure_ascii=False))
