multiplications = 0


def multiply(a, b):
    global multiplications
    multiplications += 1
    return a * b


def power(base, exponent):
    if exponent == 0:
        return 1
    half = power(base, exponent // 2)
    square = multiply(half, half)
    if exponent % 2 == 0:
        return square
    return multiply(square, base)


if __name__ == "__main__":
    print(power(2, 10))
    multiplications = 0
    assert power(3, 1000) == 3**1000
    print("Số phép nhân cho mũ 1000:", multiplications)
