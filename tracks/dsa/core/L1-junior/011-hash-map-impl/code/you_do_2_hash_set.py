from hash_map import HashMap


class HashSet:
    def __init__(self):
        self._map = HashMap()

    def __len__(self):
        return len(self._map)

    def contains(self, value):
        return self._map.get(value, False)

    def add(self, value):
        if self.contains(value):
            return False
        self._map.put(value, True)
        return True


numbers = HashSet()
print(numbers.add(5), numbers.add(5), numbers.add(8))
print(len(numbers))
