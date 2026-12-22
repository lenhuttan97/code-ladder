class Stack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("stack trống")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("stack trống")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0


if __name__ == "__main__":
    stack = Stack()
    for letter in "stack":
        stack.push(letter)
    reversed_text = ""
    while not stack.is_empty():
        reversed_text += stack.pop()
    print(reversed_text)
