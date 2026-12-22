def int_sqrt(n):
    low, high = 0, n
    while low <= high:
        mid = (low + high) // 2
        if mid * mid <= n:
            low = mid + 1
        else:
            high = mid - 1
    return high


print(int_sqrt(26))
print(int_sqrt(0))
assert all(int_sqrt(n) ** 2 <= n < (int_sqrt(n) + 1) ** 2 for n in range(2000))
