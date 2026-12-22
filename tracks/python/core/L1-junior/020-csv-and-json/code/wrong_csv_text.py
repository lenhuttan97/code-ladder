import csv

lines = ["name,qty", "bút,2", "vở,10"]
quantities = []
for row in csv.DictReader(lines):
    quantities.append(row["qty"])
print(quantities[0] + quantities[1])
print(max(quantities))
