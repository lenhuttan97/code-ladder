from datetime import datetime
from zoneinfo import ZoneInfo

start = datetime(2026, 3, 2, 9, 0, tzinfo=ZoneInfo("Asia/Ho_Chi_Minh"))
tokyo = ZoneInfo("Asia/Tokyo")
print(start.replace(tzinfo=tokyo).strftime("%H:%M"))
print(start.astimezone(tokyo).strftime("%H:%M"))
