def last_digit_sum(n):
    if n < 10:
        return n
    last_digit_sum(sum(int(digit) for digit in str(n)))


print(last_digit_sum(7))
print(last_digit_sum(48))
