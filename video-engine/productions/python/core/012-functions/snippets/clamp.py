def clamp(value, low=0, high=100):
    if value < low:
        return low
    if value > high:
        return high
    return value


print(clamp(50, 40))
print(clamp(50, high=40))
