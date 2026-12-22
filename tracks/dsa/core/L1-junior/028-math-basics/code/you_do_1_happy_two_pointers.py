from happy import next_number


def is_happy(n):
    slow, fast = n, next_number(n)
    while fast != 1 and slow != fast:
        slow = next_number(slow)
        fast = next_number(next_number(fast))
    return fast == 1


if __name__ == "__main__":
    print([n for n in range(1, 30) if is_happy(n)])
