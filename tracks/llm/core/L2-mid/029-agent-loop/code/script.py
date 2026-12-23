"""The scripted replies the fake server gives in the examples."""
from fake_claude import message, tool_use


def get(order_id):
    return tool_use("get_order", {"order_id": order_id}, id=f"toolu_{order_id}")


SUM_SHIPPING = [
    message(tool_use("list_orders", {}, id="toolu_list")),
    message(get("A100"), get("A101"), get("A102")),
    "Hai đơn đang giao (A100, A102), tổng 660.000 đồng.",
]
