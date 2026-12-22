from hash_map import HashMap


class RemovableHashMap(HashMap):
    def remove(self, key):
        bucket = self._bucket(key)
        for i, (existing, value) in enumerate(bucket):
            if existing == key:
                bucket.pop(i)
                self._size -= 1
                return value
        raise KeyError(key)

    def items(self):
        return [pair for bucket in self._buckets for pair in bucket]


if __name__ == "__main__":
    ages = RemovableHashMap()
    ages.put(3, "ba")
    ages.put(11, "mười một")
    print(ages.remove(3), ages.items(), len(ages))
