import json
from datetime import datetime, timezone
from uuid import uuid4


def make_message(kind, payload, correlation_id=None, message_id=None, created_at=None):
    return {
        "headers": {
            "id": message_id or str(uuid4()),
            "type": kind,
            "created_at": created_at or datetime.now(timezone.utc).isoformat(),
            "correlation_id": correlation_id,
        },
        "payload": payload,
    }


def to_text(message):
    return json.dumps(message, ensure_ascii=False)
