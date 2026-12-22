def next_number(n):
    total = 0
    while n > 0:
        total += (n % 10) ** 2
        n //= 10
    return total


def is_happy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = next_number(n)
    return n == 1


if __name__ == "__main__":
    path = [19]
    while path[-1] != 1:
        path.append(next_number(path[-1]))
    print(path)
    print(is_happy(19), is_happy(2))
