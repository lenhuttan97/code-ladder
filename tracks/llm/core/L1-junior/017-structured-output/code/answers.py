"""Lời giải phần Tự làm."""
import json

from pydantic import BaseModel, ValidationError

from schema import Ticket


class Contact(BaseModel):
    name: str
    phone: str | None


def parse_ticket(stop_reason: str, answer: str) -> Ticket | None:
    if stop_reason != "end_turn":
        return None
    try:
        return Ticket.model_validate_json(answer)
    except ValidationError:
        return None


def order_id_is_grounded(ticket: Ticket, message: str) -> bool:
    return ticket.order_id is None or ticket.order_id in message


def object_schema(fields: dict[str, str]) -> str:
    """JSON Schema cho một object phẳng: mọi trường bắt buộc, không nhận trường lạ."""
    return json.dumps({
        "type": "object",
        "properties": {name: {"type": kind} for name, kind in fields.items()},
        "required": list(fields),
        "additionalProperties": False,
    })
