"""A tiny in-memory broker with a fake clock, for learning only."""


class Message:
    def __init__(self, id, body):
        self.id = id
        self.body = body
        self.deliveries = 0


class Broker:
    def __init__(self, ack_timeout=30):
        self.now = 0
        self._ack_timeout = ack_timeout
        self._ready = []
        self._in_flight = {}
        self._next_id = 1

    def send(self, body, delay=0, id=None):
        if id is None:
            id = self._next_id
            self._next_id += 1
        self._ready.append((self.now + delay, Message(id, body)))

    def receive(self):
        """Hand out the first message that is due, or None. It stays in flight until ack."""
        self._requeue_expired()
        for position, (due, message) in enumerate(self._ready):
            if due <= self.now:
                del self._ready[position]
                message.deliveries += 1
                self._in_flight[message.id] = (self.now + self._ack_timeout, message)
                return message
        return None

    def ack(self, message):
        self._in_flight.pop(message.id, None)

    def reject(self, message, delay=0):
        """Give the message back now instead of waiting for the ack timeout."""
        self._in_flight.pop(message.id, None)
        self._ready.append((self.now + delay, message))

    def wait(self, seconds):
        self.now += seconds

    def __len__(self):
        return len(self._ready) + len(self._in_flight)

    def _requeue_expired(self):
        for id, (deadline, message) in list(self._in_flight.items()):
            if deadline <= self.now:
                del self._in_flight[id]
                self._ready.append((self.now, message))
