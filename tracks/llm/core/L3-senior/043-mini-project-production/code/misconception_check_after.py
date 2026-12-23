limit, spent, price = 1.0, 0.9, 0.5
if spent < limit:  # chỉ hỏi "đã vượt chưa"
    spent += price
print(f"trần {limit} USD, đã tiêu {spent} USD")
