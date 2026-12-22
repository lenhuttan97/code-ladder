from datetime import UTC, datetime

opened = datetime(2026, 3, 2, 9, 0)
now = datetime(2026, 3, 2, 3, 0, tzinfo=UTC)
print(now > opened)
