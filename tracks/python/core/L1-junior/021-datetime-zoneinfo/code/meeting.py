from datetime import UTC, datetime, timedelta
from zoneinfo import ZoneInfo

vietnam = ZoneInfo("Asia/Ho_Chi_Minh")
tokyo = ZoneInfo("Asia/Tokyo")

start = datetime(2026, 3, 2, 9, 0, tzinfo=vietnam)
end = start + timedelta(minutes=90)

print("Việt Nam:", start.strftime("%H:%M %d/%m/%Y"))
print("Kết thúc:", end.strftime("%H:%M"))
print("Tokyo:", start.astimezone(tokyo).strftime("%H:%M"))
print("Lưu:", start.astimezone(UTC).isoformat())
print("Cùng thời điểm:", start == start.astimezone(tokyo))
