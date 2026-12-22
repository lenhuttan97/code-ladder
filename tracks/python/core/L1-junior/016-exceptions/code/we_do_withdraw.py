class NotEnoughMoneyError(Exception):
    pass


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("số tiền phải lớn hơn 0")
    if amount > balance:
        raise NotEnoughMoneyError(f"thiếu {amount - balance} đồng")
    return balance - amount


for amount in [30000, 90000]:
    try:
        print("Còn lại:", withdraw(50000, amount))
    except NotEnoughMoneyError as error:
        print("Không rút được:", error)
    finally:
        print("Kết thúc giao dịch")
