def parse_quantity(text):
    quantity = int(text)
    if quantity <= 0:
        raise ValueError(f"số lượng phải lớn hơn 0, nhận được {quantity}")
    return quantity


total = 0
for text in ["3", "ba", "-2", "5"]:
    try:
        quantity = parse_quantity(text)
    except ValueError as error:
        print(f"Bỏ '{text}': {error}")
    else:
        total = total + quantity
print("Tổng:", total)
