class TwoStackQueue:
    def __init__(self):
        self._inbox = []
        self._outbox = []

    def __len__(self):
        return len(self._inbox) + len(self._outbox)

    def enqueue(self, value):
        self._inbox.append(value)

    def dequeue(self):
        if not self._outbox:
            while self._inbox:
                self._outbox.append(self._inbox.pop())
        return self._outbox.pop()


if __name__ == "__main__":
    queue = TwoStackQueue()
    queue.enqueue(1)
    queue.enqueue(2)
    first = queue.dequeue()
    queue.enqueue(3)
    print(first, queue.dequeue(), queue.dequeue())
