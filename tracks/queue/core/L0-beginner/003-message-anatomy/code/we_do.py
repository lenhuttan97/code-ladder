from messages import make_message, to_text

print(to_text(make_message(
    "user.registered",
    {"user_id": 7, "email": "an@example.com"},
    message_id="m-9",
    created_at="2026-03-01T08:00:00+00:00",
)))
