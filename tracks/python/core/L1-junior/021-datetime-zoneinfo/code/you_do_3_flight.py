from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

departure = datetime(2026, 5, 1, 23, 30, tzinfo=ZoneInfo("Asia/Ho_Chi_Minh"))
arrival = departure + timedelta(hours=5)
print(arrival.astimezone(ZoneInfo("Asia/Tokyo")).strftime("%H:%M %d/%m/%Y"))
