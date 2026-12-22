import csv

students = [{"name": "Lan", "score": 8.5}, {"name": "Minh", "score": 7}]

with open("scores.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "score"])
    writer.writeheader()
    for student in students:
        writer.writerow(student)

total = 0
count = 0
with open("scores.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        total = total + float(row["score"])
        count = count + 1
print("Trung bình:", total / count)
