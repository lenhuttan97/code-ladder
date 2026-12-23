"""Môi trường của agent: vài đơn hàng và hai công cụ."""
import copy

ORDERS = {"DH-1": {"status": "chờ giao"}, "DH-2": {"status": "đã giao"}, "DH-3": {"status": "chờ giao"}}


class Shop:
    def __init__(self):
        self.orders = copy.deepcopy(ORDERS)

    def get_order(self, order_id: str) -> str:
        order = self.orders.get(order_id)
        return order["status"] if order else "không tìm thấy đơn"

    def cancel_order(self, order_id: str) -> str:
        order = self.orders.get(order_id)
        if order is None:
            return "không tìm thấy đơn"
        if order["status"] != "chờ giao":
            return f"không hủy được: đơn {order['status']}"
        order["status"] = "đã hủy"
        return "đã hủy đơn"


TOOLS = [
    {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]}}}
    for name, description in [("get_order", "Xem trạng thái đơn hàng"), ("cancel_order", "Hủy đơn hàng")]
]
