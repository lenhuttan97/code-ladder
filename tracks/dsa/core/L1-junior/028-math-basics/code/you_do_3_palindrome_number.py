def is_palindrome(n):
    if n < 0:
        return False
    rest, reversed_number = n, 0
    while rest > 0:
        reversed_number = reversed_number * 10 + rest % 10
        rest //= 10
    return reversed_number == n


if __name__ == "__main__":
    print(*[is_palindrome(n) for n in [121, -121, 10]])
