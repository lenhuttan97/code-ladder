from sorts import merge

result = []
for part in [[1, 7], [2, 8], [3]]:
    result = merge(result, part)
print(result)
