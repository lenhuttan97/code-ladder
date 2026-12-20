total = 0
for number in range(1, 11):
    if number == 4:
        continue
    if number > 7:
        break
    print("Cộng:", number)
    total = total + number
print("Tổng:", total)
