capacity = 1
size = 0
copies = 0
for _ in range(1000):
    if size == capacity:
        copies += size
        capacity += 1
    size += 1
print(copies)
