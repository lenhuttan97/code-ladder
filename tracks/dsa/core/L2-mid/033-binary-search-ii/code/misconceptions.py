def loop_steps(low, high, is_ok, update_low):
    steps = 0
    while low < high and steps < 10:
        middle = (low + high) // 2
        if is_ok(middle):
            high = middle
        else:
            low = update_low(middle)
        steps += 1
    return steps, low, high


print("low = middle:    ", loop_steps(1, 8, lambda x: x >= 6, lambda m: m))
print("low = middle + 1:", loop_steps(1, 8, lambda x: x >= 6, lambda m: m + 1))

pile, speed = 10**17 + 1, 10
print("float ceil:", int(-(-pile / speed // 1)), "integer ceil:", (pile + speed - 1) // speed)
