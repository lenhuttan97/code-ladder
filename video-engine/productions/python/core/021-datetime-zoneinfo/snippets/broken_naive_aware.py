from datetime import UTC, datetime
a = datetime(2026, 3, 2, 9)
b = datetime(2026,3,2,3, tzinfo=UTC)
print(b > a)
