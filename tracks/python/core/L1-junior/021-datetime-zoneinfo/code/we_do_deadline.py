from datetime import datetime, timedelta

FORMAT = "%d/%m/%Y"

assigned = datetime.strptime("28/02/2026", FORMAT)
deadline = assigned + timedelta(days=7)
submitted = datetime.strptime("08/03/2026", FORMAT)

print("Hạn nộp:", deadline.strftime(FORMAT))
if submitted > deadline:
    print("Trễ", (submitted - deadline).days, "ngày")
