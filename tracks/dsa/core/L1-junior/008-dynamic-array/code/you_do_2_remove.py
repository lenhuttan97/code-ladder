from dynamic_array import DynamicArray


class RemovableArray(DynamicArray):
    def remove_at(self, index):
        self._check(index, self._size)
        value = self._items[index]
        for i in range(index, self._size - 1):
            self._items[i] = self._items[i + 1]
        self._size -= 1
        self._items[self._size] = None
        return value


if __name__ == "__main__":
    array = RemovableArray()
    for value in "abcd":
        array.append(value)
    print(array.remove_at(1))
    print([array.get(i) for i in range(len(array))])
