import json
from datetime import date
day = date(2026, 1, 5)
print(json.dumps({"date": day}))
