def dedupe(items):
    kept = 0
    for value in items:
        if kept == 0 or value != items[kept - 1]:
            items[kept] = value
            kept += 1
    return kept


if __name__ == "__main__":
    numbers = [1, 1, 2, 3, 3]
    count = dedupe(numbers)
    print(count, numbers[:count])
