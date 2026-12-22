from dynamic_array import DynamicArray


class SearchableArray(DynamicArray):
    def index_of(self, value):
        for i in range(self._size):
            if self._items[i] == value:
                return i
        return -1


array = SearchableArray()
for value in [5, 3, 5]:
    array.append(value)
print(array.index_of(5))
print(array.index_of(9))
