class CircularQueue:
    def __init__(self, capacity=4):
        self._items = [None] * capacity
        self._head = 0
        self._size = 0

    def __len__(self):
        return self._size

    def _slot(self, i):
        return (self._head + i) % len(self._items)

    def enqueue(self, value):
        if self._size == len(self._items):
            self._grow()
        self._items[self._slot(self._size)] = value
        self._size += 1

    def dequeue(self):
        if self._size == 0:
            raise IndexError("queue trống")
        value = self._items[self._head]
        self._items[self._head] = None
        self._head = self._slot(1)
        self._size -= 1
        return value

    def _grow(self):
        ordered = [self._items[self._slot(i)] for i in range(self._size)]
        self._items = ordered + [None] * len(self._items)
        self._head = 0


if __name__ == "__main__":
    queue = CircularQueue(capacity=4)
    for name in ["An", "Bình", "Chi", "Dũng"]:
        queue.enqueue(name)
    print("Phục vụ:", queue.dequeue(), queue.dequeue())
    queue.enqueue("Em")
    print("Bên trong:", queue._items)
    queue.enqueue("Giang")
    queue.enqueue("Hà")
    print("Phục vụ:", [queue.dequeue() for _ in range(len(queue))])
