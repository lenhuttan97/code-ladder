from hash_map import HashMap


class BadKey:
    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return 1

    def __eq__(self, other):
        return self.value == other.value


table = HashMap()
for i in range(100):
    table.put(BadKey(i), i)
assert table.get(BadKey(42)) == 42
print(table.longest_bucket())
