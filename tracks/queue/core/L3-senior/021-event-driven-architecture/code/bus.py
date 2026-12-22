"""An in-memory bus: every subscriber gets every event of a type, in order."""
from collections import defaultdict


class Bus:
    def __init__(self):
        self._handlers = defaultdict(list)

    def subscribe(self, event_type, handler):
        self._handlers[event_type].append(handler)

    def publish(self, event_type, data):
        for handler in self._handlers[event_type]:
            handler(data)
