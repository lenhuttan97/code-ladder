total = 0
for text in ["80000", "30,000", "40000"]:
    try:
        total = total + int(text)
    except ValueError:
        pass
print("Tổng:", total)
