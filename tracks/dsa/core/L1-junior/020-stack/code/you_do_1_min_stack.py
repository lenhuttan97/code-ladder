class MinStack:
    def __init__(self):
        self._items = []

    def push(self, value):
        smallest = value if not self._items else min(value, self._items[-1][1])
        self._items.append((value, smallest))

    def pop(self):
        return self._items.pop()[0]

    def top(self):
        return self._items[-1][0]

    def get_min(self):
        return self._items[-1][1]


if __name__ == "__main__":
    stack = MinStack()
    for value in [5, 2, 7]:
        stack.push(value)
    print(stack.get_min())
    stack.pop()
    stack.pop()
    print(stack.get_min())
