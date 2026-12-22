class DynamicArray:
    def __init__(self):
        self._items = [None]
        self._size = 0
        self.copies = 0

    def __len__(self):
        return self._size

    def get(self, index):
        self._check(index, self._size)
        return self._items[index]

    def append(self, value):
        self.insert(self._size, value)

    def insert(self, index, value):
        self._check(index, self._size + 1)
        if self._size == len(self._items):
            self._grow()
        for i in range(self._size, index, -1):
            self._items[i] = self._items[i - 1]
        self._items[index] = value
        self._size += 1

    def _grow(self):
        bigger = [None] * (2 * len(self._items))
        for i in range(self._size):
            bigger[i] = self._items[i]
            self.copies += 1
        self._items = bigger

    def _check(self, index, limit):
        if index < 0 or index >= limit:
            raise IndexError(f"vị trí {index} ngoài khoảng")


if __name__ == "__main__":
    array = DynamicArray()
    for value in "abcde":
        array.append(value)
    array.insert(1, "X")
    print([array.get(i) for i in range(len(array))])
    for n in [1_000, 10_000, 100_000]:
        array = DynamicArray()
        for i in range(n):
            array.append(i)
        print(f"n = {n}: chép {array.copies} lần")
