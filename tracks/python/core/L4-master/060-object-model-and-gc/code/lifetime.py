import gc


class Connection:
    def __init__(self, name):
        self.name = name

    def __del__(self):
        print("  closed", self.name)


gc.disable()

print("del one name")
first = Connection("A")
second = first
del first
print("  still open:", second.name)
del second

print("a cycle")
left, right = Connection("B"), Connection("C")
left.other, right.other = right, left
del left, right
print("  names are gone, nothing closed yet")
print("  collected:", gc.collect() >= 2)
