from enum import Enum, auto


class OrderStatus(Enum):
    PENDING = auto()
    PAID = auto()
    CANCELLED = auto()

    def can_become(self, other):
        return other in _NEXT[self]


_NEXT = {
    OrderStatus.PENDING: {OrderStatus.PAID, OrderStatus.CANCELLED},
    OrderStatus.PAID: {OrderStatus.CANCELLED},
    OrderStatus.CANCELLED: set(),
}


def label(status):
    match status:
        case OrderStatus.PENDING:
            return "Chờ thanh toán"
        case OrderStatus.PAID:
            return "Đã thanh toán"
        case OrderStatus.CANCELLED:
            return "Đã hủy"


print(OrderStatus.PENDING.can_become(OrderStatus.PAID))
print(OrderStatus.CANCELLED.can_become(OrderStatus.PAID))
print([label(status) for status in OrderStatus])
