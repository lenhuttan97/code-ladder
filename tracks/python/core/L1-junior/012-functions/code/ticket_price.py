def ticket_price(age, base=80000):
    if age < 6:
        return 0
    if age >= 60:
        return base // 2
    return base


print("Bé 4 tuổi:", ticket_price(4))
print("Người 30 tuổi:", ticket_price(30))
print("Người 65 tuổi:", ticket_price(65))
print("Suất 3D, 65 tuổi:", ticket_price(65, base=120000))

total = ticket_price(4) + ticket_price(30) + ticket_price(65)
print(f"Cả nhà trả: {total} đồng")
