items = ["a", "b", "c", None]
for i in range(1, 4):
    items[i] = items[i - 1]
print(items)
