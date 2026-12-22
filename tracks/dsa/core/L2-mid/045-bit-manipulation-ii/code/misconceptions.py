from solutions import add


def add_without_mask(a, b, max_steps):
    steps = 0
    while b and steps < max_steps:
        a, b = a ^ b, (a & b) << 1
        steps += 1
    return steps, b.bit_length()


print("no mask, -1 + 1: (steps, bits in carry) =", add_without_mask(-1, 1, 1000))
print("with mask:", add(-1, 1))
print("-7 // 10 =", -7 // 10, "| -7 % 10 =", -7 % 10)
print("~5 =", ~5, "| -5 >> 1 =", -5 >> 1)
