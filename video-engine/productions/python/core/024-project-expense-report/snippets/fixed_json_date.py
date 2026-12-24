import json
from datetime import date
day = date(2026, 1, 5)
text = day.isoformat()
print(json.dumps({"date": text}))
