from datetime import UTC, datetime
from zoneinfo import ZoneInfo
vn = ZoneInfo("Asia/Ho_Chi_Minh")
a = datetime(2026,3,2,9, tzinfo=vn)
b = datetime(2026,3,2,3, tzinfo=UTC)
print(b > a)
