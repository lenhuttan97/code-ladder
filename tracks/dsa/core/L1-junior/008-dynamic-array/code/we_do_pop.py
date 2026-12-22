from dynamic_array import DynamicArray


class ShrinkingArray(DynamicArray):
    def capacity(self):
        return len(self._items)

    def pop(self):
        if self._size == 0:
            raise IndexError("mảng trống")
        self._size -= 1
        value = self._items[self._size]
        self._items[self._size] = None
        if 0 < self._size <= self.capacity() // 4:
            self._items = self._items[: self.capacity() // 2]
        return value


if __name__ == "__main__":
    array = ShrinkingArray()
    for i in range(9):
        array.append(i)
    print("9 phần tử, sức chứa", array.capacity())
    for _ in range(5):
        array.pop()
    print("4 phần tử, sức chứa", array.capacity())
