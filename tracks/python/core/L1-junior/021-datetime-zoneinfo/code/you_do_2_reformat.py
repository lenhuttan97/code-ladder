from datetime import datetime

print(datetime.strptime("17/02/2026", "%d/%m/%Y").date().isoformat())
