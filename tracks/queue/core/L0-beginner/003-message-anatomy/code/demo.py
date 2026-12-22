import json
from messages import make_message, to_text

message = make_message(
    "order.created",
    {"order_id": 501, "drink": "trà", "quantity": 2},
    message_id="m-1",
    created_at="2026-03-01T07:30:00+00:00",
)
text = to_text(message)
print("trên đường đi:", type(text).__name__, len(text), "ký tự")

received = json.loads(text)
print(json.dumps(received, ensure_ascii=False, indent=2))
if received["headers"]["type"] == "order.created":
    print("pha", received["payload"]["quantity"], received["payload"]["drink"])
