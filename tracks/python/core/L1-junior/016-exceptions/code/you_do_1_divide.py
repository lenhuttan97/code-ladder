def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


print(safe_divide(6, 3))
print(safe_divide(6, 0))
