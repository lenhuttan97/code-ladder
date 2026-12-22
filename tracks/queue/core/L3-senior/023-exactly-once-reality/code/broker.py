"""At-least-once delivery: a message stays until it is acknowledged."""


class Broker:
    def __init__(self):
        self._messages = []
        self._position = 0

    def send(self, message):
        self._messages.append(message)

    def receive(self):
        """Return the oldest message without an ack, or None."""
        return self._messages[self._position] if self._position < len(self._messages) else None

    def ack(self):
        self._position += 1
