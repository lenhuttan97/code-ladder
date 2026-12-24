import time

numbers = list(range(5_000_000))

start = time.perf_counter()
total = 0
for number in numbers:
    total = total + number
loop_ms = (time.perf_counter() - start) * 1000

start = time.perf_counter()
builtin_total = sum(numbers)
builtin_ms = (time.perf_counter() - start) * 1000

print("Hai kết quả giống nhau:", total == builtin_total)
print(f"Vòng lặp Python: {loop_ms:.0f} ms")
print(f"sum() viết bằng C: {builtin_ms:.0f} ms")
print("sum() nhanh hơn:", builtin_ms < loop_ms)
