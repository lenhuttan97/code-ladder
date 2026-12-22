from datetime import datetime

texts = ["2026-03-02T09:00:00+07:00", "2026-03-02T01:30:00+00:00"]
ordered = sorted(texts, key=datetime.fromisoformat)
print(ordered[0])
