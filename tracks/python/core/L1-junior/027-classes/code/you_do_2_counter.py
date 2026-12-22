class Counter:
    def __init__(self):
        self.value = 0

    def increase(self):
        self.value = self.value + 1

    def reset(self):
        self.value = 0


first = Counter()
second = Counter()
first.increase()
first.increase()
second.increase()
first.reset()
print(first.value)
print(second.value)
