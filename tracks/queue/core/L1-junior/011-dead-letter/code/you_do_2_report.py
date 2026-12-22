reasons = ["KeyError: 'price'", "KeyError: 'id'", "JSONDecodeError: line 1"]
counts = {}
for reason in reasons:
    kind = reason.split(":")[0]
    counts[kind] = counts.get(kind, 0) + 1
print(counts)
