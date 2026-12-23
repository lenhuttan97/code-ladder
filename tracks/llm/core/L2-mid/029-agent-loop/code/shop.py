"""Two read-only tools over a small order table."""

ORDERS = {
    "A100": {"status": "shipping", "total": 250_000},
    "A101": {"status": "delivered", "total": 90_000},
    "A102": {"status": "shipping", "total": 410_000},
}


def list_orders():
    return list(ORDERS)


def get_order(order_id):
    if order_id not in ORDERS:
        raise LookupError(f"Không có đơn {order_id}.")
    return ORDERS[order_id]


FUNCTIONS = {"list_orders": list_orders, "get_order": get_order}

TOOLS = [
    {
        "name": "list_orders",
        "description": "Liệt kê mã mọi đơn hàng của người đang hỏi. Gọi trước khi chưa biết mã đơn.",
        "input_schema": {"type": "object", "properties": {}},
    },
    {
        "name": "get_order",
        "description": "Trạng thái (paid, shipping, delivered) và tổng tiền (đồng) của một đơn theo mã.",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    },
]
