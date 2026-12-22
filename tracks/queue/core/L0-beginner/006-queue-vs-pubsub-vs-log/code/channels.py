from collections import deque


class WorkQueue:
    """Each message goes to one receiver, then it is gone."""

    def __init__(self):
        self.waiting = deque()

    def send(self, message):
        self.waiting.append(message)

    def receive(self):
        return self.waiting.popleft() if self.waiting else None


class PubSub:
    """Each subscriber gets its own copy, from the moment it subscribes."""

    def __init__(self):
        self.inboxes = {}

    def subscribe(self, name):
        self.inboxes[name] = []

    def publish(self, message):
        for inbox in self.inboxes.values():
            inbox.append(message)


class Log:
    """Messages stay in order; each reader remembers its own position."""

    def __init__(self):
        self.records = []
        self.positions = {}

    def append(self, message):
        self.records.append(message)

    def read(self, reader):
        start = self.positions.get(reader, 0)
        self.positions[reader] = len(self.records)
        return self.records[start:]
