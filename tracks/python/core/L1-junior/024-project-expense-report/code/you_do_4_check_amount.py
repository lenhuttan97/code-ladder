def parse_amount(text):
    amount = int(text)
    if amount <= 0:
        raise ValueError("số tiền phải lớn hơn 0")
    return amount


for text in ["5000", "-1"]:
    try:
        print(parse_amount(text))
    except ValueError as error:
        print(error)
