from happy import next_number

n = 2
path = []
for _ in range(10):
    path.append(n)
    n = next_number(n)
print(path)
