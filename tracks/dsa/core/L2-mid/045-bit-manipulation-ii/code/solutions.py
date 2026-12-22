MASK = 0xFFFFFFFF
INT_MAX = 2**31 - 1
INT_MIN = -(2**31)


def to_signed(value: int) -> int:
    """Read the low 32 bits as a signed two's complement number."""
    value &= MASK
    return value if value <= INT_MAX else value - 2**32


def add(a: int, b: int) -> int:
    a, b = a & MASK, b & MASK
    while b:
        a, b = a ^ b, ((a & b) << 1) & MASK
    return to_signed(a)


def reverse_integer(x: int) -> int:
    sign = -1 if x < 0 else 1
    rest = abs(x)
    limit = INT_MAX if sign > 0 else -INT_MIN
    result = 0
    while rest:
        rest, digit = divmod(rest, 10)
        if result > (limit - digit) // 10:
            return 0
        result = result * 10 + digit
    return sign * result


def subtract(a: int, b: int) -> int:
    return add(a, add(~b, 1))


def add_would_overflow(a: int, b: int) -> bool:
    total = add(a, b)
    return ((a ^ total) & (b ^ total)) < 0
