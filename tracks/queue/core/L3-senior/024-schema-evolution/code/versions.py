"""Readers of an 'order placed' message, written at different times."""


def read_v1(message):
    """The old consumer. It was written strictly, and nobody dares to touch it."""
    return f"order {message['id']}: {message['total']}"


def read_v2(message):
    """The new consumer: knows about currency, still accepts messages without it."""
    return f"order {message['id']}: {message['total']} {message.get('currency', 'VND')}"
