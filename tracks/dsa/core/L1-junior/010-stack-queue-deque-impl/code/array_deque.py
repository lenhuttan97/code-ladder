from circular_queue import CircularQueue


class ArrayDeque(CircularQueue):
    def push_front(self, value):
        if self._size == len(self._items):
            self._grow()
        self._head = self._slot(-1)
        self._items[self._head] = value
        self._size += 1

    def pop_back(self):
        if self._size == 0:
            raise IndexError("deque trống")
        slot = self._slot(self._size - 1)
        value = self._items[slot]
        self._items[slot] = None
        self._size -= 1
        return value


if __name__ == "__main__":
    history = ArrayDeque()
    history.enqueue("trang 1")
    history.enqueue("trang 2")
    history.push_front("trang 0")
    print(history.pop_back(), "|", history.dequeue(), "|", len(history))
