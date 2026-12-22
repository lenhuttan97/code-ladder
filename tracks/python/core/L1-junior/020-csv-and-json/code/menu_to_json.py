import csv
import json

dishes = []
with open("menu.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        if row["available"] == "yes":
            dishes.append({"name": row["name"], "price": int(row["price"])})

with open("menu.json", "w", encoding="utf-8") as file:
    json.dump({"count": len(dishes), "dishes": dishes}, file, ensure_ascii=False)

with open("menu.json", encoding="utf-8") as file:
    menu = json.load(file)

print("Số món:", menu["count"])
for dish in menu["dishes"]:
    print(dish["name"], dish["price"] + 1000)
