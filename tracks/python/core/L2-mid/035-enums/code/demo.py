from enum import Enum


class OrderStatus(Enum):
    PENDING = "pending"
    PAID = "paid"
    CANCELLED = "cancelled"


status = OrderStatus.PAID
print(status, "|", repr(status))
print(status.name, "|", status.value)
print("compare:", status is OrderStatus.PAID, status == "paid")
print("from data:", OrderStatus("cancelled"))
print("all:", [member.value for member in OrderStatus])

try:
    OrderStatus("shipped")
except ValueError as error:
    print("ValueError:", error)
