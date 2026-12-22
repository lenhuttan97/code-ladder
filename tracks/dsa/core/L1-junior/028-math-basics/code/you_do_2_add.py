def add(a, b):
    result = []
    carry = 0
    i, j = len(a) - 1, len(b) - 1
    while i >= 0 or j >= 0 or carry:
        total = carry
        if i >= 0:
            total += a[i]
        if j >= 0:
            total += b[j]
        result.append(total % 10)
        carry = total // 10
        i -= 1
        j -= 1
    return result[::-1]


if __name__ == "__main__":
    print(add([9, 9], [2, 5]))
    print(add([5], [1, 0, 0]))
