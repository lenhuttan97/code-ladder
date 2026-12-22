from datetime import datetime
from messages import make_message, to_text

print(to_text(make_message("order.created", {"pickup_at": datetime(2026, 3, 1, 15, 0)})))
